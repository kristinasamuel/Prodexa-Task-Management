'use client';

import { useState, useEffect, useCallback, useRef, useMemo } from 'react';
import { useAuth } from '@clerk/nextjs';
import { Task, NewTask, UpdateTask, taskService, setClerkToken } from '@/services/tasks';
import { authService } from '@/services/auth';
import { getTasksCacheVersion } from '@/utils/taskSync';

// Cache for tasks with TTL
const TASKS_CACHE = {
  data: [] as Task[],
  timestamp: 0,
  userId: '',
  ttl: 30000, // 30 seconds cache for better UX - tasks show immediately
  cacheVersion: 0, // Track cache version for invalidation
};

export const useTasks = () => {
  const { getToken } = useAuth();
  const [tasks, setTasks] = useState<Task[]>(() => {
    // Initialize from cache if valid
    const cached = TASKS_CACHE.data;
    const now = Date.now();
    if (cached &&
        TASKS_CACHE.timestamp + TASKS_CACHE.ttl > now &&
        TASKS_CACHE.cacheVersion === getTasksCacheVersion()) {
      return cached;
    }
    return [];
  });
  const [loading, setLoading] = useState<boolean>(false);
  const [isAdding, setIsAdding] = useState<boolean>(false);
  const [isUpdating, setIsUpdating] = useState<boolean>(false);
  const [isDeleting, setIsDeleting] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const abortControllerRef = useRef<AbortController | null>(null);
  const hasInitialized = useRef(false);
  const isMounted = useRef(false);

  // Initialize token on mount
  useEffect(() => {
    isMounted.current = true;
    const initializeToken = async () => {
      try {
        const token = await getToken();
        if (token && isMounted.current) {
          setClerkToken(token);
        }
      } catch (err) {
        console.error('Failed to get Clerk token:', err);
      }
    };
    initializeToken();
    return () => {
      isMounted.current = false;
    };
  }, [getToken]);

  // Listen for task updates from other components (like AI chatbot)
  useEffect(() => {
    const handleTasksUpdated = () => {
      // Force a refetch when tasks are updated elsewhere
      fetchTasks();
    };

    window.addEventListener('tasksUpdated', handleTasksUpdated);

    return () => {
      window.removeEventListener('tasksUpdated', handleTasksUpdated);
    };
  }, []);

  const fetchTasks = useCallback(async () => {
    // Cancel any pending request
    if (abortControllerRef.current) {
      abortControllerRef.current.abort();
    }

    abortControllerRef.current = new AbortController();

    try {
      // Get fresh token from Clerk
      const token = await getToken();

      console.log('[useTasks] Fetching tasks, token exists:', !!token);

      if (!token) {
        // Fallback to localStorage for backward compatibility
        const fallbackToken = authService.getToken();
        if (fallbackToken) {
          setClerkToken(fallbackToken);
          console.log('[useTasks] Using fallback token from localStorage');
        } else {
          // No token available - return cached tasks or empty array
          // Don't set loading state, just use what we have
          console.warn('[useTasks] No authentication token found');
          return;
        }
      } else {
        setClerkToken(token);
      }

      // Check if we have valid cached data for this user and cache hasn't been invalidated
      const now = Date.now();
      const currentCacheVersion = getTasksCacheVersion();
      const userId = token || ''; // Use token as proxy for user identity, fallback to empty string

      if (TASKS_CACHE.data.length > 0 &&
          TASKS_CACHE.userId === userId &&
          TASKS_CACHE.timestamp + TASKS_CACHE.ttl > now &&
          TASKS_CACHE.cacheVersion === currentCacheVersion) {
        console.log('[useTasks] Using cached tasks:', TASKS_CACHE.data.length);
        setTasks([...TASKS_CACHE.data]);
        return;
      }

      // Fetch tasks in background without showing loading state if we have old cached data
      const hasOldData = TASKS_CACHE.data.length > 0;
      if (!hasOldData && isMounted.current) {
        setLoading(true);
      }
      setError(null);

      console.log('[useTasks] Calling API to fetch tasks...');
      const tasksData = await taskService.getTasks();
      console.log('[useTasks] Tasks fetched:', tasksData.length);

      // Update cache
      TASKS_CACHE.data = tasksData;
      TASKS_CACHE.timestamp = now;
      TASKS_CACHE.userId = userId;
      TASKS_CACHE.cacheVersion = currentCacheVersion;

      setTasks(tasksData);
    } catch (err: any) {
      if (err.name !== 'AbortError') {
        console.error('[useTasks] Failed to fetch tasks:', err);
        console.error('[useTasks] Error details:', err.response?.data || err.message);
        setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
      }
    } finally {
      if (isMounted.current) {
        setLoading(false);
      }
    }
  }, [getToken]);

  useEffect(() => {
    // Only initialize once
    if (!hasInitialized.current) {
      hasInitialized.current = true;
      fetchTasks();
    }

    // Cleanup on unmount
    return () => {
      if (abortControllerRef.current) {
        abortControllerRef.current.abort();
      }
    };
  }, [fetchTasks]);

  const addTask = useCallback(async (taskData: NewTask) => {
    try {
      setError(null);
      // Get fresh token from Clerk
      const token = await getToken();
      if (token) {
        setClerkToken(token);
      } else {
        const fallbackToken = authService.getToken();
        if (fallbackToken) {
          setClerkToken(fallbackToken);
        } else {
          throw new Error('No authentication token found');
        }
      }

      const newTask = await taskService.createTask(taskData);

      // Optimistic update: add task to list immediately
      setTasks(prev => {
        const newTasks = [...prev, newTask];
        // Update cache
        TASKS_CACHE.data = newTasks;
        TASKS_CACHE.timestamp = Date.now();
        TASKS_CACHE.cacheVersion = getTasksCacheVersion(); // Update to current version
        return newTasks;
      });

      return { success: true, task: newTask };
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Failed to add task';
      setError(errorMessage);
      // Refetch to ensure consistency if optimistic update failed
      await fetchTasks();
      return { success: false, error: errorMessage };
    }
  }, [fetchTasks, getToken]);

  const updateTask = useCallback(async (taskId: string, taskData: UpdateTask) => {
    try {
      setError(null);
      // Get fresh token from Clerk
      const token = await getToken();
      if (token) {
        setClerkToken(token);
      } else {
        const fallbackToken = authService.getToken();
        if (fallbackToken) {
          setClerkToken(fallbackToken);
        } else {
          throw new Error('No authentication token found');
        }
      }

      const updatedTask = await taskService.updateTask(taskId, taskData);

      // Optimistic update: update task in list immediately
      setTasks(prev => {
        const newTasks = prev.map(task =>
          task.id === taskId ? updatedTask : task
        );
        // Update cache
        TASKS_CACHE.data = newTasks;
        TASKS_CACHE.timestamp = Date.now();
        TASKS_CACHE.cacheVersion = getTasksCacheVersion(); // Update to current version
        return newTasks;
      });

      return { success: true, task: updatedTask };
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Failed to update task';
      setError(errorMessage);
      // Refetch to ensure consistency if optimistic update failed
      await fetchTasks();
      return { success: false, error: errorMessage };
    }
  }, [fetchTasks, getToken]);

  const deleteTask = useCallback(async (taskId: string) => {
    try {
      setError(null);
      console.log('[useTasks] Deleting task:', taskId);
      
      // Get fresh token from Clerk
      const token = await getToken();
      console.log('[useTasks] Got token for delete:', token ? 'YES' : 'NO');
      
      if (token) {
        setClerkToken(token);
      } else {
        const fallbackToken = authService.getToken();
        if (fallbackToken) {
          setClerkToken(fallbackToken);
        } else {
          throw new Error('No authentication token found');
        }
      }

      console.log('[useTasks] Calling deleteTask API...');
      await taskService.deleteTask(taskId);
      console.log('[useTasks] Task deleted successfully');

      // Optimistic update: remove task from list immediately
      setTasks(prev => {
        const newTasks = prev.filter(task => task.id !== taskId);
        // Update cache
        TASKS_CACHE.data = newTasks;
        TASKS_CACHE.timestamp = Date.now();
        TASKS_CACHE.cacheVersion = getTasksCacheVersion();
        return newTasks;
      });

      console.log('[useTasks] Task removed from UI');
      return { success: true };
    } catch (err: any) {
      console.error('[useTasks] Delete task error:', err);
      console.error('[useTasks] Error details:', err.response?.data || err.message);
      
      const errorMessage = err instanceof Error ? err.message : 'Failed to delete task';
      setError(errorMessage);
      alert(`Error deleting task: ${errorMessage}`);
      
      // Refetch to ensure consistency if optimistic update failed
      await fetchTasks();
      return { success: false, error: errorMessage };
    }
  }, [fetchTasks, getToken]);

  const toggleTaskCompletion = useCallback(async (taskId: string) => {
    try {
      setError(null);
      // Get fresh token from Clerk
      const token = await getToken();
      if (token) {
        setClerkToken(token);
      } else {
        const fallbackToken = authService.getToken();
        if (fallbackToken) {
          setClerkToken(fallbackToken);
        } else {
          throw new Error('No authentication token found');
        }
      }

      const updatedTask = await taskService.toggleTaskCompletion(taskId);

      // Optimistic update: update task completion status immediately
      setTasks(prev => {
        const newTasks = prev.map(task =>
          task.id === taskId ? updatedTask : task
        );
        // Update cache
        TASKS_CACHE.data = newTasks;
        TASKS_CACHE.timestamp = Date.now();
        TASKS_CACHE.cacheVersion = getTasksCacheVersion(); // Update to current version
        return newTasks;
      });

      return { success: true, task: updatedTask };
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Failed to toggle task completion';
      setError(errorMessage);
      // Refetch to ensure consistency if optimistic update failed
      await fetchTasks();
      return { success: false, error: errorMessage };
    }
  }, [fetchTasks, getToken]);

  // Memoize the return value to prevent unnecessary re-renders
  return useMemo(() => ({
    tasks,
    loading,
    error,
    addTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion,
    refetch: fetchTasks,
  }), [tasks, loading, error, addTask, updateTask, deleteTask, toggleTaskCompletion, fetchTasks]);
};
