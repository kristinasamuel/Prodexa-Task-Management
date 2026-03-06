'use client';

import { useEffect, useState } from 'react';
import { useTasks } from '@/hooks/useTasks';
import { useUser, useAuth } from '@clerk/nextjs';
import { useRouter } from 'next/navigation';
import TaskForm from '@/components/tasks/TaskForm';
import TaskList from '@/components/tasks/TaskList';
import { Task } from '@/services/tasks';
import { setClerkToken } from '@/services/tasks';

const TasksPage = () => {
  const { tasks, loading: tasksLoading, error, addTask, updateTask, deleteTask, toggleTaskCompletion, refetch } = useTasks();
  const { isLoaded, isSignedIn, user } = useUser();
  const { getToken } = useAuth();
  const router = useRouter();
  const [editingTaskId, setEditingTaskId] = useState<string | null>(null);
  const [editingTaskTitle, setEditingTaskTitle] = useState('');
  const [editingTaskDescription, setEditingTaskDescription] = useState('');
  const [editingTaskPriority, setEditingTaskPriority] = useState<'low' | 'medium' | 'high'>('medium');
  const [editingTaskDueDate, setEditingTaskDueDate] = useState('');
  const [isSettingToken, setIsSettingToken] = useState(false);

  // Set Clerk token when user is signed in
  useEffect(() => {
    const setToken = async () => {
      if (isSignedIn && user && !isSettingToken) {
        try {
          setIsSettingToken(true);
          const token = await getToken();
          console.log('[TasksPage] Got token:', token ? token.substring(0, 30) + '...' : 'NONE');
          if (token) {
            setClerkToken(token);
          }
        } catch (err) {
          console.error('[TasksPage] Failed to get Clerk token:', err);
        } finally {
          setIsSettingToken(false);
        }
      }
    };
    setToken();
  }, [isSignedIn, user, getToken]);

  // Redirect to login if not authenticated
  useEffect(() => {
    if (isLoaded && !isSignedIn) {
      router.push('/login');
    }
  }, [isLoaded, isSignedIn, router]);

  // Refetch tasks immediately when signed in
  useEffect(() => {
    if (isLoaded && isSignedIn && !isSettingToken) {
      console.log('[TasksPage] Refetching tasks...');
      refetch();
    }
  }, [isLoaded, isSignedIn, isSettingToken, refetch]);

  // Listen for task updates from AI chatbot
  useEffect(() => {
    const handleTasksUpdated = () => {
      refetch();
    };

    window.addEventListener('tasksUpdated', handleTasksUpdated);

    return () => {
      window.removeEventListener('tasksUpdated', handleTasksUpdated);
    };
  }, [refetch]);

  if (!isLoaded) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-emerald-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  const handleAddTask = async (title: string, description: string, priority: 'low' | 'medium' | 'high', dueDate: string) => {
    console.log('[TasksPage] Adding task:', { title, description, priority, dueDate });
    try {
      const result = await addTask({ title, description, priority, dueDate });
      console.log('[TasksPage] Task add result:', result);
    } catch (err) {
      console.error('[TasksPage] Failed to add task:', err);
    }
  };

  const handleToggleTask = async (id: string) => {
    try {
      await toggleTaskCompletion(id);
    } catch (err) {
      console.error('Failed to toggle task:', err);
    }
  };

  const startEditingTask = (task: Task) => {
    setEditingTaskId(task.id);
    setEditingTaskTitle(task.title);
    setEditingTaskDescription(task.description || '');
    setEditingTaskPriority(task.priority || 'medium');
    setEditingTaskDueDate(task.due_date || '');
  };

  const saveEditedTask = async (id: string) => {
    try {
      await updateTask(id, {
        title: editingTaskTitle,
        description: editingTaskDescription,
        priority: editingTaskPriority,
        dueDate: editingTaskDueDate
      });
      setEditingTaskId(null);
    } catch (err) {
      console.error('Failed to update task:', err);
    }
  };

  const cancelEditingTask = () => {
    setEditingTaskId(null);
  };

  const handleDeleteTask = async (id: string) => {
    await deleteTask(id);
  };

  const handleUpdateTask = async (id: string, data: any) => {
    try {
      await updateTask(id, data);
    } catch (err) {
      console.error('Failed to update task:', err);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-emerald-50 via-teal-50 to-cyan-50">
      <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="px-4 py-6 sm:px-0">
          <div className="lg:flex lg:items-center lg:justify-between mb-6">
            <div className="min-w-0 flex-1">
              <h1 className="text-2xl font-bold leading-7 text-gray-900 sm:truncate sm:text-3xl sm:tracking-tight">
                My Tasks
              </h1>
              <p className="mt-2 text-gray-600">Manage your tasks efficiently and stay organized</p>
            </div>
          </div>

          <div className="mt-6 grid grid-cols-1 gap-6">
            <div className="bg-white overflow-hidden shadow rounded-lg">
              <TaskForm onSubmit={handleAddTask} loading={false} error={error} />
            </div>

            <TaskList
              tasks={tasks}
              loading={false}
              error={error}
              onToggleComplete={handleToggleTask}
              onUpdate={handleUpdateTask}
              onDelete={handleDeleteTask}
            />
          </div>
        </div>
      </div>
    </div>
  );
};

export default TasksPage;
