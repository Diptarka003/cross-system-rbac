
import { jest } from "@jest/globals";

const mockVerifyIdToken = jest.fn();
jest.unstable_mockModule("../src/firebaseAdmin.js", () => ({
  default: { auth: () => ({ verifyIdToken: mockVerifyIdToken }) },
}));


const { verifyToken, requireRole } = await import("../src/middleware/auth.js");

describe("Unit Tests — Token Validation & Role-based Access", () => {
  beforeEach(() => jest.clearAllMocks());

  test("should return 401 if token is missing", async () => {
    const req = { headers: {} };
    const res = { status: jest.fn().mockReturnThis(), json: jest.fn() };
    const next = jest.fn();

    await verifyToken(req, res, next);

    expect(res.status).toHaveBeenCalledWith(401);
    expect(res.json).toHaveBeenCalledWith({ error: "Missing or invalid token" });
    expect(next).not.toHaveBeenCalled();
  });

  test("should call next if token is valid", async () => {
    mockVerifyIdToken.mockResolvedValueOnce({ uid: "user123", role: "admin" });

    const req = { headers: { authorization: "Bearer validToken" } };
    const res = { status: jest.fn().mockReturnThis(), json: jest.fn() };
    const next = jest.fn();

    await verifyToken(req, res, next);

    expect(mockVerifyIdToken).toHaveBeenCalledWith("validToken");
    expect(req.user).toEqual({ uid: "user123", role: "admin" });
    expect(next).toHaveBeenCalledTimes(1);
  });

  test("should return 401 if Firebase verification fails", async () => {
    mockVerifyIdToken.mockRejectedValueOnce(new Error("Invalid token"));

    const req = { headers: { authorization: "Bearer invalidToken" } };
    const res = { status: jest.fn().mockReturnThis(), json: jest.fn() };
    const next = jest.fn();

    await verifyToken(req, res, next);

    expect(res.status).toHaveBeenCalledWith(401);
    expect(res.json).toHaveBeenCalledWith({ error: "Invalid token" });
    expect(next).not.toHaveBeenCalled();
  });

  test("should call next if user has allowed role", () => {
    const req = { user: { role: "admin" } };
    const res = { status: jest.fn().mockReturnThis(), json: jest.fn() };
    const next = jest.fn();

    const middleware = requireRole(["admin", "user"]);
    middleware(req, res, next);

    expect(next).toHaveBeenCalledTimes(1);
  });

  test("should return 403 if user role is not allowed", () => {
    const req = { user: { role: "guest" } };
    const res = { status: jest.fn().mockReturnThis(), json: jest.fn() };
    const next = jest.fn();

    const middleware = requireRole(["admin", "user"]);
    middleware(req, res, next);

    expect(res.status).toHaveBeenCalledWith(403);
    expect(res.json).toHaveBeenCalledWith({ error: "Forbidden: Insufficient role" });
    expect(next).not.toHaveBeenCalled();
  });

  test("should return 403 if user has no role", () => {
    const req = { user: {} };
    const res = { status: jest.fn().mockReturnThis(), json: jest.fn() };
    const next = jest.fn();

    const middleware = requireRole(["admin"]);
    middleware(req, res, next);

    expect(res.status).toHaveBeenCalledWith(403);
    expect(res.json).toHaveBeenCalledWith({ error: "Forbidden: Insufficient role" });
    expect(next).not.toHaveBeenCalled();
  });
});
