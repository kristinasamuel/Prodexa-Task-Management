// Service to handle AI chatbot integration with task management
import { Task } from '@/services/tasks';

class AIChatbotTaskSyncService {
  private static instance: AIChatbotTaskSyncService;

  // Singleton pattern
  public static getInstance(): AIChatbotTaskSyncService {
    if (!AIChatbotTaskSyncService.instance) {
      AIChatbotTaskSyncService.instance = new AIChatbotTaskSyncService();
    }
    return AIChatbotTaskSyncService.instance;
  }

  /**
   * Check if an AI response contains task-related information
   */
  public isTaskRelatedResponse(response: string): boolean {
    const taskKeywords = [
      'task', 'add', 'create', 'delete', 'remove', 'complete', 'finish',
      'done', 'update', 'edit', 'list', 'show', 'view', 'todo'
    ];

    const lowerResponse = response.toLowerCase();
    return taskKeywords.some(keyword => lowerResponse.includes(keyword));
  }

  /**
   * Extract task information from AI response
   */
  public extractTaskInfoFromResponse(response: string): {
    isTaskOperation: boolean;
    operationType?: 'add' | 'list' | 'update' | 'complete' | 'delete';
    taskDetails?: Partial<Task>;
    message: string;
  } {
    const lowerResponse = response.toLowerCase();

    // Check for different operation types
    if (lowerResponse.includes('added') || lowerResponse.includes('created')) {
      return {
        isTaskOperation: true,
        operationType: 'add',
        message: response
      };
    } else if (lowerResponse.includes('listed') || lowerResponse.includes('showing') || lowerResponse.includes('here are your tasks')) {
      return {
        isTaskOperation: true,
        operationType: 'list',
        message: response
      };
    } else if (lowerResponse.includes('updated') || lowerResponse.includes('changed')) {
      return {
        isTaskOperation: true,
        operationType: 'update',
        message: response
      };
    } else if (lowerResponse.includes('completed') || lowerResponse.includes('finished') || lowerResponse.includes('done')) {
      return {
        isTaskOperation: true,
        operationType: 'complete',
        message: response
      };
    } else if (lowerResponse.includes('deleted') || lowerResponse.includes('removed')) {
      return {
        isTaskOperation: true,
        operationType: 'delete',
        message: response
      };
    }

    return {
      isTaskOperation: false,
      message: response
    };
  }

  /**
   * Notify the task management system that tasks may have been updated via AI
   */
  public notifyTasksUpdated(): void {
    // Dispatch a custom event that can be listened to by the tasks page
    window.dispatchEvent(new CustomEvent('tasksUpdated'));
  }

  /**
   * Format AI response for better display in the chat interface
   */
  public formatAIResponse(response: string): string {
    // Clean up any internal command markers that might have leaked through
    let cleanedResponse = response.replace(/TASK_OPERATION:[A-Z_]+:.*/, '');

    // Add emoji indicators for task operations
    if (cleanedResponse.toLowerCase().includes('added') || cleanedResponse.toLowerCase().includes('created')) {
      cleanedResponse = `✅ ${cleanedResponse}`;
    } else if (cleanedResponse.toLowerCase().includes('completed') || cleanedResponse.toLowerCase().includes('done')) {
      cleanedResponse = `✔️ ${cleanedResponse}`;
    } else if (cleanedResponse.toLowerCase().includes('deleted') || cleanedResponse.toLowerCase().includes('removed')) {
      cleanedResponse = `🗑️ ${cleanedResponse}`;
    } else if (cleanedResponse.toLowerCase().includes('updated')) {
      cleanedResponse = `🔄 ${cleanedResponse}`;
    }

    return cleanedResponse.trim();
  }
}

export const aiChatbotTaskSyncService = AIChatbotTaskSyncService.getInstance();