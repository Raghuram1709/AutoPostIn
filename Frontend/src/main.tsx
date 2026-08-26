import { createRoot } from 'react-dom/client'
import { Provider } from "react-redux";
import './styles/global.css'
import App from './App';

import { store } from './store/store';
import AuthProvider from './providers/AuthProvider';

createRoot(document.getElementById('root')!).render(
  <Provider store={store}>
    <AuthProvider>   
      <App />
    </AuthProvider>
  </Provider>,
)
