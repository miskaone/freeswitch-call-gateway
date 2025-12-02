import { createRouter, createWebHistory } from 'vue-router';
import CallsView from '../views/CallsView.vue';
import CallDetailView from '../views/CallDetailView.vue';

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'calls',
      component: CallsView,
    },
    {
      path: '/calls/:id',
      name: 'call-detail',
      component: CallDetailView,
      props: true,
    },
  ],
});

export default router;
