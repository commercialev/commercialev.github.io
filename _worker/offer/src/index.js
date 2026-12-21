import { EmailMessage } from 'cloudflare:email';
import { handle } from './handler.js';

export default {
  fetch(request, env) {
    return handle(request, env, { EmailMessage, fetch: (...args) => fetch(...args) });
  },
};
