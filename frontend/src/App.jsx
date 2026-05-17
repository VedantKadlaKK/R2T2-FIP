import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

import {
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid
} from "recharts";

function App() {

  const [summary, setSummary] = useState(null);

  const [transactions, setTransactions] = useState([]);

  const [fraudTransactions, setFraudTransactions] =
    useState([]);

  const [lastUpdated, setLastUpdated] =
    useState("");

  const [riskAnalytics, setRiskAnalytics] =
    useState(null);

  const [token, setToken] =
    useState(
      localStorage.getItem("token") || ""
    );

  const [username, setUsername] =
    useState("");

  const [password, setPassword] =
    useState("");

  const [isRegister, setIsRegister] =
    useState(false);

  const [email, setEmail] =
    useState("");

  useEffect(() => {

    if (!token) return;

    fetchDashboardData();

    const interval = setInterval(() => {

      fetchDashboardData();

    }, 5000);

    return () => clearInterval(interval);

  }, [token]);

  const fetchDashboardData = async () => {

    try {

      const config = {
        headers: {
          Authorization: `Bearer ${token}`
        }
      };

      const summaryResponse = await axios.get(
        "/api/transactions/analytics/summary",
        config
      );

      const transactionResponse = await axios.get(
        "/api/transactions/",
        config
      );

      const fraudResponse = await axios.get(
        "/api/transactions/fraudulent",
        config
      );

      const analyticsResponse = await axios.get(
        "/api/transactions/analytics/risk-distribution",
        config
      );

      setSummary(summaryResponse.data);

      setTransactions(transactionResponse.data);

      setFraudTransactions(
        fraudResponse.data.transactions
      );

      setRiskAnalytics(
        analyticsResponse.data
      );

      setLastUpdated(
        new Date().toLocaleTimeString()
      );

    } catch (error) {

      console.error(error);
    }
  };

  const handleAuth = async () => {

    try {

      if (isRegister) {

        await axios.post(
          "/api/auth/register",
          {
            username,
            email,
            password
          }
        );

        alert("Registration Successful");

        setIsRegister(false);

        return;
      }

      const formData = new URLSearchParams();

      formData.append("username", username);

      formData.append("password", password);

      const response = await axios.post(
        "/api/auth/login",
        formData,
        {
          headers: {
            "Content-Type":
              "application/x-www-form-urlencoded"
          }
        }
      );

      localStorage.setItem(
        "token",
        response.data.access_token
      );

      setToken(response.data.access_token);

    } catch (error) {

      console.error(error);

      alert("Authentication Failed");
    }
  };

  const logout = () => {

    localStorage.removeItem("token");

    setToken("");

    setTransactions([]);

    setFraudTransactions([]);

    setSummary(null);
  };
const startDemo = async () => {

    try {

        const response = await axios.post(
            "/api/demo/start"
        )

        alert(response.data.message)

    } catch (error) {

        console.error(error)
    }
}

const stopDemo = async () => {

    try {

        const response = await axios.post(
            "/api/demo/stop"
        )

        alert(response.data.message)

    } catch (error) {

        console.error(error)
    }
}
  const chartData = summary ? [
    {
      name: "Transactions",
      value: summary.total_transactions
    },
    {
      name: "Fraud",
      value: summary.fraudulent_transactions
    }
  ] : [];
  if (!token) {

    return (

      <div
        style={{
          height: "100vh",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          backgroundColor: "#0f172a",
          color: "white"
        }}
      >

        <div
          style={{
            backgroundColor: "#1e293b",
            padding: "40px",
            borderRadius: "12px",
            width: "350px"
          }}
        >

          <h1>
            R2T2-FIP
          </h1>

          <h3>
            {
              isRegister
                ? "Register"
                : "Login"
            }
          </h3>

          <input
            placeholder="Username"
            value={username}
            onChange={(e) =>
              setUsername(e.target.value)
            }
            style={{
              width: "100%",
              marginBottom: "10px",
              padding: "10px"
            }}
          />

          {
            isRegister && (

              <input
                placeholder="Email"
                value={email}
                onChange={(e) =>
                  setEmail(e.target.value)
                }
                style={{
                  width: "100%",
                  marginBottom: "10px",
                  padding: "10px"
                }}
              />
            )
          }

          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) =>
              setPassword(e.target.value)
            }
            style={{
              width: "100%",
              marginBottom: "10px",
              padding: "10px"
            }}
          />

          <button
            onClick={handleAuth}
            style={{
              width: "100%",
              padding: "10px",
              cursor: "pointer"
            }}
          >

            {
              isRegister
                ? "Register"
                : "Login"
            }

          </button>

          <p
            style={{
              marginTop: "15px",
              cursor: "pointer"
            }}
            onClick={() =>
              setIsRegister(!isRegister)
            }
          >

            {
              isRegister
                ? "Already have account? Login"
                : "Create new account"
            }

          </p>

        </div>

      </div>
    );
  }
  return (

    <div className="dashboard">

      <div className="topbar">

        <div>
          <h1>R2T2-FIP Dashboard</h1>
<button
  onClick={startDemo}
  style={{
    padding: "10px 20px",
    backgroundColor: "#2563eb",
    color: "white",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    marginBottom: "20px"
  }}
>
  Start Demo
</button>

<button
  onClick={stopDemo}
  style={{
    padding: "10px 20px",
    backgroundColor: "#dc2626",
    color: "white",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    marginLeft: "10px"
  }}
>
  Stop Demo
</button>
          <p className="last-updated">
            Last Updated: {lastUpdated}
          </p>
        </div>

        <div
          style={{
            display: "flex",
            gap: "20px",
            alignItems: "center"
          }}
        >

          <div className="live-indicator">
            ● LIVE
          </div>

          <button
            onClick={logout}
            style={{
              padding: "8px 12px",
              cursor: "pointer"
            }}
          >
            Logout
          </button>

        </div>

      </div>

      {
        summary && (

          <div className="kpi-grid">

            <div className="kpi-card">
              <h3>Total Transactions</h3>

              <p>
                {summary.total_transactions}
              </p>
            </div>

            <div className="kpi-card">
              <h3>Total Volume</h3>

              <p>
                ₹
                {summary.total_transaction_volume}
              </p>
            </div>

            <div className="kpi-card">
              <h3>Fraud Transactions</h3>

              <p>
                {summary.fraudulent_transactions}
              </p>
            </div>

          </div>
        )
      }

      <div className="section">

        <h2>Transaction Analytics</h2>

        <div className="chart-container">

          <BarChart
            width={600}
            height={300}
            data={chartData}
          >

            <CartesianGrid strokeDasharray="3 3" />

            <XAxis dataKey="name" />

            <YAxis />

            <Tooltip />

            <Bar dataKey="value" />

          </BarChart>

        </div>

      </div>

      <div className="section">

        <h2>Recent Transactions</h2>

        <div className="table-container">

          <table>

            <thead>

              <tr>
                <th>TXN ID</th>
                <th>Amount</th>
                <th>Merchant</th>
                <th>Risk</th>
                <th>Fraud</th>
              </tr>

            </thead>

            <tbody>

              {
                [...transactions]
                .reverse()
                .slice(0, 10)
                .map((txn) => (

                    <tr key={txn.id}>

                      <td>
                        {txn.transaction_id}
                      </td>

                      <td>
                        ₹{txn.amount}
                      </td>

                      <td>
                        {txn.merchant}
                      </td>

                      <td>
                        {txn.risk_score}
                      </td>

                      <td
                        className={
                          txn.is_fraudulent
                            ? "fraud-yes"
                            : "fraud-no"
                        }
                      >

                        {
                          txn.is_fraudulent
                            ? "YES"
                            : "NO"
                        }

                      </td>

                    </tr>
                  ))
              }

            </tbody>

          </table>

        </div>

      </div>

      {
        riskAnalytics && (

          <div className="section">

            <h2>Risk Distribution</h2>

            <div
              style={{
                display: "flex",
                gap: "40px",
                flexWrap: "wrap"
              }}
            >

              <div className="chart-container">

                <PieChart
                  width={400}
                  height={300}
                >

                  <Pie
                    data={[
                      {
                        name: "Low Risk",
                        value:
                          riskAnalytics
                            .risk_distribution
                            .low_risk
                      },
                      {
                        name: "Medium Risk",
                        value:
                          riskAnalytics
                            .risk_distribution
                            .medium_risk
                      },
                      {
                        name: "High Risk",
                        value:
                          riskAnalytics
                            .risk_distribution
                            .high_risk
                      }
                    ]}
                    dataKey="value"
                    outerRadius={100}
                    label
                  >

                    <Cell fill="#22c55e" />

                    <Cell fill="#facc15" />

                    <Cell fill="#ef4444" />

                  </Pie>

                  <Tooltip />

                </PieChart>

              </div>

              <div className="chart-container">

                <h3>Top Risky Merchants</h3>

                {
                  riskAnalytics
                    .top_risky_merchants
                    .map((merchant, index) => (

                      <p key={index}>

                        {merchant[0]}
                        {" : "}
                        {merchant[1]}

                      </p>
                    ))
                }

              </div>

            </div>

          </div>
        )
      }

      <div className="section">

        <h2>Fraud Alerts</h2>

        <div className="fraud-list">

          {
            [...fraudTransactions]
            .reverse()
            .slice(0, 10)
            .map((txn) => (

              <div
                key={txn.id}
                className="fraud-item"
              >

                {txn.transaction_id}
                {" | "}
                ₹{txn.amount}
                {" | "}
                {txn.location}

              </div>
            ))
          }

        </div>

      </div>

    </div>
  );
}

export default App;
