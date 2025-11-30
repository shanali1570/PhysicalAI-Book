import { isAxiosError } from 'axios';

interface ErrorDetail {
  message: string;
  detail?: any;
  statusCode?: number;
}

/**
 * Logs an error to the console and potentially to a remote logging service.
 * @param error The error object or message.
 * @param context Optional context to include with the log.
 */
export function logError(error: any, context?: Record<string, any>): void {
  console.error("Frontend Error:", error, context);
  // In a real application, you would send this to a logging service like Sentry, LogRocket, etc.
  // Example: Sentry.captureException(error, { extra: context });
}

/**
 * Handles an error, displaying a user-friendly message and logging the full error.
 * @param error The error object or message.
 * @param userMessage Optional custom message to display to the user.
 */
export function handleError(error: any, userMessage?: string): ErrorDetail {
  let errorMessage: string;
  let errorDetail: any = error;
  let statusCode: number | undefined;

  if (isAxiosError(error)) {
    errorMessage = userMessage || error.response?.data?.message || error.message;
    errorDetail = error.response?.data || error.toJSON();
    statusCode = error.response?.status;
  } else if (error instanceof Error) {
    errorMessage = userMessage || error.message;
  } else if (typeof error === 'string') {
    errorMessage = userMessage || error;
  } else {
    errorMessage = userMessage || 'An unknown error occurred.';
  }

  logError(error, { userMessage, detail: errorDetail, statusCode });

  // You might want to show a toast/notification to the user here
  // Example: toast.error(errorMessage);

  return { message: errorMessage, detail: errorDetail, statusCode };
}

/**
 * Example usage:
 * try {
 *   // some async operation
 * } catch (error) {
 *   handleError(error, "Failed to load data.");
 * }
 */
