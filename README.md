# Chatbot Application

A chatbot application built with Flask backend and React frontend, powered by Groq AI.

## Setup

### Backend
1. Navigate to the `Chatbot things` folder
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add your Groq API key:
   ```
   GROQ_API_KEY=your_api_key_here
   ```
4. Run the server:
   ```
   python server.py
   ```

### Frontend
1. Navigate to the `Chatbot things/frontend` folder
2. Install dependencies:
   ```
   npm install
   ```
3. Run the development server:
   ```
   npm run dev
   ```

## Usage

Open your browser and go to `http://localhost:5173/` to use the chatbot.

## Tech Stack

- Backend: Flask, Groq API
- Frontend: React, Vite
