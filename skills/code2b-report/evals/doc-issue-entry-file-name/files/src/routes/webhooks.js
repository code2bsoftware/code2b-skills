import { Router } from 'express';
import { verifySignature } from '../middleware/verifySignature.js';
import { createCaseForCall } from '../cases.js';

export const webhooksRouter = Router();

// Payload: { callId, callerNumber, summary, transcriptUrl }
webhooksRouter.post('/call-ended', verifySignature, async (req, res) => {
  const event = JSON.parse(req.body.toString('utf8'));
  await createCaseForCall(event);
  res.status(204).end();
});
