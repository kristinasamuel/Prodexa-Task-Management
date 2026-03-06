import axios, { AxiosInstance, InternalAxiosRequestConfig } from 'axios';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL;

if (!API_BASE_URL) {
  console.error('NEXT_PUBLIC_API_BASE_URL is not defined. Please check your environment variables.');
}

// Remove trailing slash if present to avoid double slashes in URL
const BASE_URL = API_BASE_URL ? (API_BASE_URL.endsWith('/') ? API_BASE_URL.slice(0, -1) : API_BASE_URL) : '';

// Store for the Clerk token
let clerkToken: string | null = null;

// Function to update the Clerk token (called from components using useAuth)
export const setClerkToken = (token: string | null) => {
  clerkToken = token;
};

// Function to get the current token (for use in hooks)
export const getCurrentToken = (): string | null => {
  return clerkToken;
};

class ApiService {
  private axiosInstance: AxiosInstance;

  constructor() {
    this.axiosInstance = axios.create({
      baseURL: BASE_URL,
      withCredentials: true, // Enable credentials for cross-origin requests
    });

    // Request interceptor to add JWT token
    this.axiosInstance.interceptors.request.use(
      async (config: InternalAxiosRequestConfig) => {
        // Use Clerk token directly
        const token = clerkToken;

        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Response interceptor to handle token expiration
    this.axiosInstance.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          // Token expired or invalid, clear stored token
          clerkToken = null;
          // Don't redirect automatically - let the component handle it
          console.warn('Authentication failed. Please sign in again.');
        }
        return Promise.reject(error);
      }
    );
  }

  getAxiosInstance(): AxiosInstance {
    return this.axiosInstance;
  }
}

export const apiService = new ApiService();
export default apiService.getAxiosInstance();
