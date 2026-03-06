import api, { setClerkToken } from './api';

export interface Task {
  id: string;
  title: string;
  description: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
  user_id: string;
  priority: 'low' | 'medium' | 'high';
  due_date: string | null;
  tags: Array<{
    id: string;
    name: string;
    user_id: string;
  }>;
}

export interface NewTask {
  title: string;
  description?: string;
  completed?: boolean;
  priority?: 'low' | 'medium' | 'high'; // Matching backend enum
  dueDate?: string; // ISO 8601 string
  tag_ids?: string[];
}

export interface UpdateTask {
  title?: string;
  description?: string;
  completed?: boolean;
  priority?: 'low' | 'medium' | 'high'; // Matching backend enum
  dueDate?: string; // ISO 8601 string
  tag_ids?: string[];
}

// Re-export setClerkToken for use in hooks
export { setClerkToken };

import { invalidateTasksCache, addCacheBuster } from '@/utils/taskSync';

class TaskService {
  async getTasks(): Promise<Task[]> {
    try {
      // Add cache busting parameter
      const urlWithCacheBuster = addCacheBuster('/api/tasks');
      const response = await api.get(urlWithCacheBuster);
      return response.data;
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to fetch tasks';
      throw new Error(errorMessage);
    }
  }

  async createTask(task: NewTask): Promise<Task> {
    try {
      // Transform frontend field names to backend field names
      const transformedTask = {
        ...task,
        due_date: task.dueDate, // Convert dueDate to due_date
      };
      delete (transformedTask as any).dueDate; // Remove the original field

      const response = await api.post(`/api/tasks`, transformedTask);
      // Invalidate cache to trigger refresh
      invalidateTasksCache();
      return response.data;
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to create task';
      throw new Error(errorMessage);
    }
  }

  async updateTask(taskId: string, task: UpdateTask): Promise<Task> {
    try {
      // Transform frontend field names to backend field names
      const transformedTask = {
        ...task,
        due_date: task.dueDate, // Convert dueDate to due_date
      };
      delete (transformedTask as any).dueDate; // Remove the original field

      const response = await api.put(`/api/tasks/${taskId}`, transformedTask);
      // Invalidate cache to trigger refresh
      invalidateTasksCache();
      return response.data;
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to update task';
      throw new Error(errorMessage);
    }
  }

  async deleteTask(taskId: string): Promise<void> {
    try {
      console.log('[tasks.ts] Deleting task:', taskId);
      const response = await api.delete(`/api/tasks/${taskId}`);
      console.log('[tasks.ts] Delete response status:', response.status);
      // Invalidate cache to trigger refresh
      invalidateTasksCache();
    } catch (error: any) {
      console.error('[tasks.ts] Delete task error:', error);
      console.error('[tasks.ts] Error response:', error.response?.data);
      console.error('[tasks.ts] Error status:', error.response?.status);
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to delete task';
      throw new Error(errorMessage);
    }
  }

  async toggleTaskCompletion(taskId: string): Promise<Task> {
    try {
      const response = await api.patch(`/api/tasks/${taskId}/complete`);
      // Invalidate cache to trigger refresh
      invalidateTasksCache();
      return response.data;
    } catch (error: any) {
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to toggle task completion';
      throw new Error(errorMessage);
    }
  }
}

export const taskService = new TaskService();
export default taskService;