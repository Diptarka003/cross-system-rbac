import express from "express"
import { requireRole, verifyToken } from "../middleware/auth.js";

const router=express.Router()


router.get("/public", (req, res) => {
  res.json({ message: "Welcome! This route is public." });
});

router.get("/protected", verifyToken, (req, res) => {
  res.json({
    message: "You are authenticated!",
    user: req.user,
  });
});

router.get("/editor", verifyToken, requireRole(["editor", "admin"]), (req, res) => {
  res.json({ message: "Editor access granted." });
});

router.get("/admin", verifyToken, requireRole(["admin"]), (req, res) => {
  res.json({ message: "Admin access granted." });
});


export default router
