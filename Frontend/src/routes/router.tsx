import { createBrowserRouter } from 'react-router-dom';
import DashboardLayout from '../layouts/DashboardLayout';
import Analytics from '../pages/Analytics/Analytics';
import Settings from '../pages/Settings/Settings';
import LinkedInConnect from '../pages/Auth/LinkedInConnect';
import AIChat from '../pages/AIChat';
import { SignUpForm } from '../components/auth/SignUp';
import AuthLayout from '../layouts/AuthLayout';
import { SignInForm } from '../components/auth/SignIn';
import Post from '../pages/posts/Post';
import Drafts from '../pages/Drafts/Drafts';

export const router = createBrowserRouter([
  {
    path: '/',
    element: <DashboardLayout />,
    children: [
      { index: true, element: <AIChat /> },
      {
        path: 'posts',
        children: [
          { index: true, element: <Post/> },
        ]
      },
      {
        path: 'drafts',
        children: [
          { index: true, element: <Drafts/> },
          
        ]
      },
      { path: 'analytics', element: <Analytics /> },
      { path: 'settings', element: <Settings /> },
    ]
  },
  {
    path: '/',
    element: <AuthLayout/>,
    children: [
      { path: 'linkedin', element: <LinkedInConnect /> },
      { path: 'signup', element: <SignUpForm /> },
      { path: 'signin', element: < SignInForm/> },
      
    ]
  }
]);
