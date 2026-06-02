'use client';

import React, { useState, useRef, useEffect } from 'react';
import { Send, MessageCircle, X } from 'lucide-react';
import ReactMarkdown from 'react-markdown';

interface Message {
  id: string;
  text: string;
  sender: 'user' | 'bot';
  sources?: string[];
}

interface HistoryEntry {
  role: 'user' | 'assistant';
  content: string;
}

/**
 * Validates that a message is legitimate and not raw context/retrieved files
 * Filters out any message that appears to be a raw file path or metadata
 */
const isValidMessage = (message: Message): boolean => {
  // Reject messages that are just file paths (e.g., "knowledge-base\faqs\warranty.md")
  const filePathPattern = /^[\w\-./\\]+\.(md|txt|json)$/i;
  if (filePathPattern.test(message.text.trim())) {
    console.warn('[ChatWidget] Filtered out invalid message:', message);
    return false;
  }

  // Reject messages that appear to be metadata or empty
  if (!message.text || message.text.trim().length === 0) {
    return false;
  }

  // Ensure sender is valid
  if (message.sender !== 'user' && message.sender !== 'bot') {
    return false;
  }

  return true;
};

export default function ChatWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [messages, setMessages] = useState<Message[]>([
    {
      id: '1',
      text: 'Welcome to **TechNova Support**! 👋\n\nHow can I help you today? Feel free to ask about:\n- Our products and features\n- Pricing and plans\n- Technical support\n- General inquiries',
      sender: 'bot',
    },
  ]);
  const [history, setHistory] = useState<HistoryEntry[]>([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);



  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async () => {
    if (!input.trim()) return;

    // Add user message to display
    const userMessage: Message = {
      id: Date.now().toString(),
      text: input,
      sender: 'user',
    };

    setMessages((prev) => [...prev, userMessage]);
    const questionText = input;
    setInput('');
    setIsLoading(true);

    // Add user message to history
    const updatedHistory = [
      ...history,
      { role: 'user' as const, content: questionText },
    ];
    setHistory(updatedHistory);

    try {
      // Send to FastAPI backend with full conversation history
      const response = await fetch('http://127.0.0.1:8000/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          question: questionText,
          category: selectedCategory,
          history: updatedHistory,
        }),
        mode: 'cors',
        credentials: 'include',
      });

      if (!response.ok) {
        const errorText = await response.text();
        throw new Error(`Server returned ${response.status}: ${errorText || response.statusText}`);
      }

      const data = await response.json();

      // Extract response text and sources directly from backend
      const cleanedText = data.response || data.message || 'Sorry, I could not process your request.';
      const sources = data.sources || [];

      // Add bot message with extracted sources
      const botMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: cleanedText,
        sender: 'bot',
        sources: sources.length > 0 ? sources : undefined,
      };

      setMessages((prev) => [...prev, botMessage]);

      // Add bot response to history
      setHistory((prev) => [
        ...prev,
        { role: 'assistant' as const, content: cleanedText },
      ]);
    } catch (error) {
      let errorText = 'Connection failed.';
      
      if (error instanceof TypeError && error.message.includes('Failed to fetch')) {
        errorText = 'Cannot reach backend at http://127.0.0.1:8000. Is it running? Check the terminal.';
      } else if (error instanceof Error) {
        errorText = error.message;
      }

      const errorMessage: Message = {
        id: (Date.now() + 1).toString(),
        text: `⚠️ **Error:** ${errorText}`,
        sender: 'bot',
      };
      setMessages((prev) => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  return (
    <div className="fixed bottom-3 sm:bottom-6 right-3 sm:right-6 z-50 font-sans">
      {/* Chat Widget Button */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white rounded-full p-3 sm:p-4 shadow-lg hover:shadow-xl transition-all duration-300 transform hover:scale-110 flex-shrink-0"
        aria-label="Open chat"
        title="Open TechNova Support"
      >
        {isOpen ? (
          <X size={20} />
        ) : (
          <MessageCircle size={20} />
        )}
      </button>

      {/* Chat Window */}
      {isOpen && (
        <div className="fixed bottom-16 sm:absolute sm:bottom-20 right-0 left-0 sm:left-auto w-screen sm:w-[90vw] md:w-[500px] max-h-[70vh] sm:max-h-[700px] bg-white rounded-lg shadow-2xl flex flex-col overflow-hidden animate-in slide-in-from-bottom-5 duration-300">
          {/* Header */}
          <div className="bg-gradient-to-r from-blue-600 to-purple-600 text-white p-4 sm:p-5">
            <h3 className="font-semibold text-base sm:text-lg">TechNova Support</h3>
            <p className="text-xs sm:text-sm text-blue-100">We're here to help!</p>
          </div>

          {/* Category Filter - Clean state update only */}
          <div className="border-b border-gray-200 bg-white px-4 sm:px-5 py-2.5 sm:py-3">
            <label className="text-xs font-semibold text-gray-700 block mb-2">
              Filter by Category:
            </label>
            <select
              value={selectedCategory}
              onChange={(e) => {
                // Only update the category for the NEXT query - no side effects on displayed messages
                setSelectedCategory(e.target.value);
              }}
              className="w-full border border-gray-300 rounded-lg px-2.5 sm:px-3 py-1.5 sm:py-2 text-xs sm:text-sm text-gray-900 bg-white focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
            >
              <option value="All">All Categories</option>
              <option value="Company">Company</option>
              <option value="Faqs">FAQs</option>
              <option value="Policies">Policies</option>
              <option value="Products">Products</option>
              <option value="Release_notes">Release Notes</option>
              <option value="Support_tickets">Support Tickets</option>
            </select>
          </div>

          {/* Messages Container - STRICT MESSAGE-LEVEL SCOPE */}
          <div className="flex-1 overflow-y-auto p-3 sm:p-5 space-y-3 sm:space-y-4 bg-gradient-to-b from-gray-50 to-white">
            {/* 
              IMPORTANT: Messages are filtered to ensure only valid chat messages are displayed.
              Raw file paths, metadata, or context docs are never rendered here.
              Source badges are ONLY rendered within their associated assistant message bubble.
            */}
            {messages
              .filter(isValidMessage) // Filter out invalid/raw file path messages
              .map((message) => (
              <div
                key={message.id}
                className={`flex ${
                  message.sender === 'user' ? 'justify-end' : 'justify-start'
                } animate-in fade-in slide-in-from-bottom-2`}
              >
                <div className={`flex flex-col ${message.sender === 'user' ? 'items-end' : 'items-start'} w-full`}>
                  <div
                    className={`flex-shrink-0 max-w-[85%] sm:max-w-sm px-3 sm:px-4 py-2.5 sm:py-3 rounded-xl ${
                      message.sender === 'user'
                        ? 'bg-gradient-to-r from-blue-500 to-blue-600 text-white rounded-br-none shadow-md'
                        : 'bg-white text-gray-900 border border-gray-200 rounded-bl-none shadow-sm hover:shadow-md transition-shadow'
                    }`}
                  >
                    {/* Message Text with Markdown Support */}
                    <div className={`text-xs sm:text-sm leading-relaxed ${message.sender === 'user' ? 'text-white' : 'text-gray-800'}`}>
                      <ReactMarkdown
                        components={{
                          p: ({ node, ...props }) => <p className="mb-2 last:mb-0" {...props} />,
                          ul: ({ node, ...props }) => <ul className="list-disc list-inside mb-2 space-y-1" {...props} />,
                          li: ({ node, ...props }) => <li className="ml-2" {...props} />,
                          strong: ({ node, ...props }) => <strong className="font-semibold" {...props} />,
                          em: ({ node, ...props }) => <em className="italic" {...props} />,
                          code: ({ node, ...props }) => (
                            <code className={`px-2 py-1 rounded text-xs font-mono ${
                              message.sender === 'user' 
                                ? 'bg-blue-400 text-white' 
                                : 'bg-gray-200 text-gray-900'
                            }`} {...props} />
                          ),
                        }}
                      >
                        {message.text}
                      </ReactMarkdown>
                    </div>
                  </div>

                  {/* 
                    Sources/References Section - STRICTLY MESSAGE-SCOPED
                    These badges are ONLY rendered for assistant messages that have sources.
                    They are NOT rendered globally or outside their message context.
                  */}
                  {message.sources && message.sources.length > 0 && (
                    <div className="mt-2 sm:mt-3 w-full max-w-[85%] sm:max-w-sm">
                      <p className="text-xs font-semibold text-gray-600 mb-1.5">📄 Sources:</p>
                      <div className="flex flex-wrap gap-1.5 sm:gap-2">
                        {message.sources.map((source, idx) => {
                          // Extract just the filename from the full path
                          const filename = source.split('/').pop() || source;
                          return (
                            <span
                              key={idx}
                              className="inline-flex items-center gap-1 text-xs bg-gray-100 text-gray-700 px-2 sm:px-2.5 py-0.5 sm:py-1 rounded-full border border-gray-300 hover:bg-gray-200 hover:border-gray-400 transition-all cursor-default"
                              title={source}
                            >
                              <span>📑</span>
                              <span className="truncate">{filename}</span>
                            </span>
                          );
                        })}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            ))}

            {isLoading && (
              <div className="flex justify-start animate-in fade-in">
                <div className="bg-white text-gray-800 border border-gray-200 rounded-xl px-3 sm:px-4 py-2.5 sm:py-3 rounded-bl-none shadow-sm">
                  <div className="flex space-x-2">
                    <div className="w-2 h-2 bg-blue-500 rounded-full animate-bounce"></div>
                    <div className="w-2 h-2 bg-blue-500 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                    <div className="w-2 h-2 bg-blue-500 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                  </div>
                </div>
              </div>
            )}

            <div ref={messagesEndRef} />
          </div>

          {/* Input Area */}
          <div className="border-t border-gray-200 p-3 sm:p-4 bg-white">
            <div className="flex gap-2">
              <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Type your question..."
                className="flex-1 border border-gray-300 rounded-lg px-3 sm:px-4 py-2 sm:py-2.5 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent text-xs sm:text-sm text-gray-900 placeholder-gray-500 bg-white transition-all min-w-0"
                disabled={isLoading}
              />
              <button
                onClick={handleSendMessage}
                disabled={isLoading || !input.trim()}
                className="bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 disabled:from-gray-400 disabled:to-gray-400 text-white rounded-lg px-3 sm:px-4 py-2 sm:py-2.5 transition-all duration-200 hover:shadow-md disabled:cursor-not-allowed flex items-center justify-center flex-shrink-0"
                title="Send message"
              >
                <Send size={16} />
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
