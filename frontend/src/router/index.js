import { createRouter, createWebHistory } from 'vue-router'
import Login from '@/views/Login.vue'
import Register from '@/views/Register.vue'
import Admin from '@/views/Admin.vue'
import Customer from '@/views/Customer.vue'
import Professional from '@/views/Professional.vue'
import Statistics from '@/views/Statistics.vue'

const routes = [
  {
    path: '/',
    name: 'login',
    component: Login
  },
  {
    path: '/register',
    name: 'register',
    component: Register
  },
  {
    path: '/admin',
    name: 'admin',
    component: Admin,
    beforeEnter: (to, from, next) => {
      const token = localStorage.getItem('token');
      if (!token) {
        next('/');
      } else {
        next();
      }
    },
    children: [
      {
        path: 'statistics',
        name: 'admin-statistics',
        component: Statistics
      }
    ]
  },
  {
    path: '/customer/:username',
    name: 'customer',
    component: Customer,
    props: true,
    beforeEnter: (to, from, next) => {
      const token = localStorage.getItem('token');
      if (!token) {
        next('/');
      } else {
        next();
      }
    },
    children: [
      {
        path: 'statistics',
        name: 'customer-statistics',
        component: Statistics,
        props: true
      }
    ]
  },
  {
    path: '/professional/:username',
    name: 'professional',
    component: Professional,
    beforeEnter: (to, from, next) => {
      const token = localStorage.getItem('token');
      if (!token) {
        next('/');
      } else {
        next();
      }
    }
  }
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

export default router
