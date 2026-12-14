import React from 'react';
import ReactDOM from 'react-dom/client';
import { BrowserRouter } from 'react-router-dom';
import { CssBaseline, ThemeProvider, createTheme } from '@mui/material';
import App from './App';
import { ProgressProvider } from './context/ProgressContext';
import './styles.css';

const theme = createTheme({ palette: { primary: { main: '#1565c0' } } });

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <BrowserRouter basename={import.meta.env.BASE_URL}>
        <ProgressProvider>
          <App />
        </ProgressProvider>
      </BrowserRouter>
    </ThemeProvider>
  </React.StrictMode>,
);
