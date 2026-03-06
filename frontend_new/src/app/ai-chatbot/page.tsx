'use client';

import { useState, useRef, useEffect } from 'react';
import { useUser, useAuth } from '@clerk/nextjs';
import { useRouter } from 'next/navigation';

// Import for task synchronization
import { taskService } from '@/services/tasks';
import { aiChatbotTaskSyncService } from '@/services/aiChatbotTaskSync';

const AIChatbotPage = () => {
  const [messages, setMessages] = useState<{ id: number; text: string; sender: 'user' | 'ai'; timestamp: Date }[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const { isLoaded, isSignedIn, user } = useUser();
  const { getToken } = useAuth();
  const router = useRouter();
  const [tokenReady, setTokenReady] = useState(false);

  // Get and cache the Clerk token
  useEffect(() => {
    const fetchToken = async () => {
      if (isSignedIn) {
        try {
          const token = await getToken();
          if (token) {
            setTokenReady(true);
          } else {
            console.error('Failed to get Clerk token');
          }
        } catch (error) {
          console.error('Error getting token:', error);
        }
      }
    };
    fetchToken();
  }, [isSignedIn, getToken]);

  useEffect(() => {
    if (isLoaded && !isSignedIn) {
      router.push('/login');
    }
  }, [isLoaded, isSignedIn, router]);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputValue.trim() || isLoading) return;

    const userMessage = {
      id: Date.now(),
      text: inputValue,
      sender: 'user' as const,
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Get fresh token from Clerk
      const token = await getToken();

      if (!token) {
        throw new Error('No authentication token found. Please sign in again.');
      }

      const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL;

      if (!API_BASE_URL) {
        throw new Error('API configuration error. Please contact support.');
      }

      console.log('Sending chat request with token:', token.substring(0, 20) + '...');

      const response = await fetch(`${API_BASE_URL}/api/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify({
          message: inputValue,
          conversation_id: localStorage.getItem('chat_conversation_id') || null,
        }),
      });

      console.log('Chat response status:', response.status);

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        console.error('Chat error:', errorData);
        if (response.status === 401) {
          throw new Error('Authentication failed. Please sign in again.');
        } else if (response.status === 403) {
          throw new Error('Access denied. Please check your credentials.');
        }
        throw new Error(errorData.detail || errorData.message || `HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      console.log('Chat response data:', data);

      if (data.conversation_id) {
        localStorage.setItem('chat_conversation_id', data.conversation_id);
      }

      // Format the AI response for better display
      const formattedResponse = aiChatbotTaskSyncService.formatAIResponse(data.response || data.message || 'I received your message.');

      const aiMessage = {
        id: Date.now() + 1,
        text: formattedResponse,
        sender: 'ai' as const,
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, aiMessage]);

      // Check if the response contains task-related information and notify the task system
      if (aiChatbotTaskSyncService.isTaskRelatedResponse(aiMessage.text)) {
        const taskInfo = aiChatbotTaskSyncService.extractTaskInfoFromResponse(aiMessage.text);

        if (taskInfo.isTaskOperation) {
          // Notify the task management system that tasks may have been updated
          aiChatbotTaskSyncService.notifyTasksUpdated();
        }
      }
    } catch (error) {
      console.error('Error communicating with AI:', error);

      // Handle timeout specifically
      if (error instanceof Error && error.name === 'AbortError') {
        const timeoutMessage = {
          id: Date.now() + 1,
          text: "The request took too long. The AI might be processing a complex request. Please try again.",
          sender: 'ai' as const,
          timestamp: new Date(),
        };
        setMessages(prev => [...prev, timeoutMessage]);
      } else {
        const errorMessage = {
          id: Date.now() + 1,
          text: `Sorry, I encountered an error: ${error instanceof Error ? error.message : 'Unknown error occurred'}. Please try again.`,
          sender: 'ai' as const,
          timestamp: new Date(),
        };
        setMessages(prev => [...prev, errorMessage]);
      }
    } finally {
      setIsLoading(false);
    }
  };

  const formatTime = (date: Date) => {
    return date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  if (!isLoaded || !isSignedIn || !tokenReady) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-emerald-600 mx-auto"></div>
          <p className="mt-4 text-lg text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-emerald-50 via-teal-50 to-cyan-50">
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="bg-white rounded-2xl shadow-xl overflow-hidden border border-gray-100">
          <div className="bg-gradient-to-r from-emerald-600 via-teal-600 to-cyan-600 px-6 py-5">
            <h1 className="text-2xl font-bold text-white">AI Todo Chatbot</h1>
            <p className="text-emerald-100 text-sm mt-1">Organize your tasks and stay productive.</p>
          </div>

          <div className="h-96 overflow-y-auto p-4 bg-gradient-to-b from-gray-50 to-white">
            {messages.length === 0 ? (
              <div className="h-full flex flex-col items-center justify-center text-gray-500">
                <div className="bg-gradient-to-r from-emerald-100 to-teal-100 p-5 rounded-full mb-4 shadow-sm">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-10 w-10 text-emerald-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 10h.01M12 10h.01M16 10h.01M9 16H5a2 2 0 01-2-2V6a2 2 0 012-2h14a2 2 0 012 2v8a2 2 0 01-2 2h-5l-5 5v-5z" />
                  </svg>
                </div>
                <p className="text-lg font-medium text-gray-700">Start a conversation to manage your tasks!</p>
                <div className="mt-5 text-sm text-left max-w-md">
                  <p className="font-semibold text-gray-700">Try these commands:</p>
                  <ul className="list-disc list-inside mt-2 space-y-1 text-gray-600">
                    <li>Add tasks: "Add a task to buy groceries"</li>
                    <li>List tasks: "Show me my tasks"</li>
                    <li>Complete task: "Mark task 1 as complete"</li>
                    <li>Delete task: "Delete the meeting task"</li>
                    <li>Multiple tasks: "Add task to email John, schedule meeting, and review report"</li>
                  </ul>
                </div>
              </div>
            ) : (
              <div className="space-y-4">
                {messages.map((message) => (
                  <div
                    key={message.id}
                    className={`flex ${message.sender === 'user' ? 'justify-end' : 'justify-start'}`}
                  >
                    <div
                      className={`max-w-xs lg:max-w-md px-5 py-3 rounded-2xl ${
                        message.sender === 'user'
                          ? 'bg-gradient-to-r from-emerald-600 via-teal-600 to-cyan-600 text-white shadow-md'
                          : 'bg-gradient-to-r from-gray-100 to-gray-200 text-gray-800 shadow-sm'
                      }`}
                    >
                      <div className="whitespace-pre-wrap">{message.text}</div>
                      <div
                        className={`text-xs mt-2 ${
                          message.sender === 'user' ? 'text-emerald-100' : 'text-gray-500'
                        }`}
                      >
                        {formatTime(message.timestamp)}
                      </div>
                    </div>
                  </div>
                ))}
                {isLoading && (
                  <div className="flex justify-start">
                    <div className="bg-gradient-to-r from-gray-100 to-gray-200 text-gray-800 max-w-xs px-4 py-3 rounded-2xl shadow-sm">
                      <div className="flex space-x-2">
                        <div className="w-2 h-2 bg-emerald-400 rounded-full animate-bounce"></div>
                        <div className="w-2 h-2 bg-teal-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                        <div className="w-2 h-2 bg-cyan-400 rounded-full animate-bounce" style={{ animationDelay: '0.4s' }}></div>
                      </div>
                    </div>
                  </div>
                )}
                <div ref={messagesEndRef} />
              </div>
            )}
          </div>

          <form onSubmit={handleSubmit} className="border-t border-gray-200 p-5 bg-gradient-to-r from-gray-50 to-white">
            <div className="flex space-x-3">
              <input
                type="text"
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                placeholder="Ask me to manage your tasks..."
                className="flex-1 border border-gray-300 rounded-xl px-5 py-3 focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent bg-white shadow-sm"
                disabled={isLoading}
              />
              <button
                type="submit"
                disabled={isLoading || !inputValue.trim()}
                className="bg-gradient-to-r from-emerald-600 via-teal-600 to-cyan-600 text-white px-7 py-3 rounded-xl hover:from-emerald-700 hover:via-teal-700 hover:to-cyan-700 focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 shadow-md"
              >
                Send
              </button>
            </div>
            <p className="mt-3 text-xs text-gray-500">
              Examples: "Add a task to call mom", "Show my tasks", "Complete task 1", "Add tasks to email John and review report"
            </p>
          </form>
        </div>
      </div>
    </div>
  );
};

export default AIChatbotPage;
