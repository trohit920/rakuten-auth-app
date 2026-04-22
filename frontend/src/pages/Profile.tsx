import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export function Profile() {
  const { user, signOut } = useAuth();
  const navigate = useNavigate();

  const handleSignOut = async () => {
    await signOut();
    navigate("/signin");
  };

  if (!user) return null;

  return (
    <div className="auth-container">
      <h1>Profile</h1>
      <div className="profile-card">
        <div className="profile-field">
          <span className="label">ID</span>
          <span className="value">{user.id}</span>
        </div>
        <div className="profile-field">
          <span className="label">Email</span>
          <span className="value">{user.email}</span>
        </div>
        <div className="profile-field">
          <span className="label">Member since</span>
          <span className="value">
            {new Date(user.created_at).toLocaleDateString()}
          </span>
        </div>
      </div>
      <button onClick={handleSignOut} className="signout-btn">
        Sign Out
      </button>
    </div>
  );
}
