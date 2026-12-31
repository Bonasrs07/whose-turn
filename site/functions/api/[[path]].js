// The page and the API share one address. Everything under /api goes to the Python Worker.
export function onRequest({ request, env }) {
  return env.API.fetch(request);
}
