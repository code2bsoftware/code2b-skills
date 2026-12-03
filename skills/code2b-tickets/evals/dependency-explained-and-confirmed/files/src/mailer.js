import nodemailer from 'nodemailer';

const transport = nodemailer.createTransport(process.env.SMTP_URL);

// attachments: [{ filename, content: Buffer }]
export async function sendMail({ to, subject, text, attachments = [] }) {
  return transport.sendMail({ from: 'orders@example.invalid', to, subject, text, attachments });
}
