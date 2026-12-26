import express from 'express';
import { config } from './config.js';
import { webhooksRouter } from './routes/webhooks.js';
import { casesRouter } from './routes/cases.js';

const app = express();
app.use('/webhooks', express.raw({ type: 'application/json' }), webhooksRouter);
app.use(express.json());
app.use('/v1/cases', casesRouter);
app.use((req, res) => res.status(404).json({ error: 'not_found' }));
app.listen(config.port);
