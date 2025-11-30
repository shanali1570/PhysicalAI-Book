import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import Chatbot from '../../src/components/Chatbot'; // Adjust path as needed

describe('Chatbot Component', () => {
  it('renders the chatbot input and send button', () => {
    render(<Chatbot />);
    expect(screen.getByPlaceholderText(/Ask a question about the textbook/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Send/i })).toBeInTheDocument();
  });

  it('updates input field on user typing', async () => {
    const user = userEvent.setup();
    render(<Chatbot />);
    const input = screen.getByPlaceholderText(/Ask a question about the textbook/i);
    await user.type(input, 'Hello chatbot');
    expect(input).toHaveValue('Hello chatbot');
  });

  it('sends message and displays response', async () => {
    // Mock fetch or axios if Chatbot makes actual API calls
    global.fetch = jest.fn(() =>
      Promise.resolve({
        ok: true,
        json: () => Promise.resolve({ answer: 'Mocked response to your question.' }),
      } as Response)
    );

    const user = userEvent.setup();
    render(<Chatbot />);
    const input = screen.getByPlaceholderText(/Ask a question about the textbook/i);
    const sendButton = screen.getByRole('button', { name: /Send/i });

    await user.type(input, 'Test question');
    fireEvent.click(sendButton);

    await waitFor(() => {
      expect(screen.getByText(/Test question/)).toBeInTheDocument(); // User's message
      expect(screen.getByText(/Mocked response to your question./)).toBeInTheDocument(); // Bot's response
    });

    expect(input).toHaveValue(''); // Input should clear after sending
  });

  it('displays error message on API failure', async () => {
    global.fetch = jest.fn(() =>
      Promise.resolve({
        ok: false,
        json: () => Promise.resolve({ detail: 'API error' }),
      } as Response)
    );

    const user = userEvent.setup();
    render(<Chatbot />);
    const input = screen.getByPlaceholderText(/Ask a question about the textbook/i);
    const sendButton = screen.getByRole('button', { name: /Send/i });

    await user.type(input, 'Error question');
    fireEvent.click(sendButton);

    await waitFor(() => {
      expect(screen.getByText(/Failed to get a response/i)).toBeInTheDocument();
    });
  });

  // Add more tests for contextual queries, loading states, UI interactions, etc.
});
