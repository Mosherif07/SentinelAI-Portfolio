import "./App.css";

function App() {
  return (
    <div className="dashboard">

      <header className="header">
        <h1>🛡️ SentinelAI</h1>
        <p>Intelligent CCTV Tampering Detection System</p>
      </header>

      <main className="main-content">

        <section className="status-card">
          <h2>System Status</h2>
          <div className="status normal">
            🟢 CAMERA NORMAL
          </div>
        </section>

        <section className="camera-card">
          <h2>📹 Live Camera Feed</h2>

          <div className="camera-placeholder">
            Camera Feed Coming Soon
          </div>
        </section>

        <section className="metrics">
          <div className="metric-card">
            <h3>Brightness</h3>
            <p>95.20</p>
          </div>

          <div className="metric-card">
            <h3>Blur</h3>
            <p>120.50</p>
          </div>

          <div className="metric-card">
            <h3>Movement</h3>
            <p>2.30</p>
          </div>
        </section>

        <section className="alerts-card">
          <h2>🚨 Recent Alerts</h2>
          <p>No recent alerts</p>
        </section>

      </main>

    </div>
  );
}

export default App;