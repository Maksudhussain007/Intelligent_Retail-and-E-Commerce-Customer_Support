import { NextResponse, type NextRequest } from "next/server";
// API endpoints enforce JWT/RBAC. Middleware adds browser security headers without
// trusting client-side localStorage as an authentication boundary.
export function middleware(_request: NextRequest) {
  const response = NextResponse.next();
  response.headers.set("X-Content-Type-Options", "nosniff");
  response.headers.set("Referrer-Policy", "strict-origin-when-cross-origin");
  response.headers.set("X-Frame-Options", "DENY");
  return response;
}
export const config = { matcher: ["/((?!_next/static|_next/image|favicon.ico).*)"] };
