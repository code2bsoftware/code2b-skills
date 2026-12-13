import { Router } from 'express';
import { orders } from './orders';

export const routes = Router();
routes.use(orders);
