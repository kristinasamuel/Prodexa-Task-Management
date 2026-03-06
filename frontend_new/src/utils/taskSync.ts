// Utility functions for task synchronization between AI chatbot and tasks page

// Global cache invalidation counter for tasks
let tasksCacheVersion = 0;

/**
 * Invalidate the tasks cache to force a refresh
 */
export const invalidateTasksCache = () => {
  tasksCacheVersion++;
  // Dispatch a custom event that can be listened to by other components
  window.dispatchEvent(new CustomEvent('tasksUpdated'));
};

/**
 * Get the current cache version
 */
export const getTasksCacheVersion = () => {
  return tasksCacheVersion;
};

/**
 * Add cache busting parameter to URL
 */
export const addCacheBuster = (url: string) => {
  return `${url}${url.includes('?') ? '&' : '?'}_cache=${tasksCacheVersion}`;
};