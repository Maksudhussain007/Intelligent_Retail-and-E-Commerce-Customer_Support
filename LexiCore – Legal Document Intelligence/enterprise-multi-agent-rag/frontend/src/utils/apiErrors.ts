export async function responseError(response: Response): Promise<Error> {
  let detail = `Request failed (${response.status})`;
  try { const body = await response.json(); if (typeof body.detail === "string") detail = body.detail; } catch { /* retain safe generic error */ }
  return new Error(detail);
}
