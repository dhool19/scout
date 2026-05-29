/* global chrome */

import { useState } from "react";
import "./App.css";

function App() {
  const [input, setInput] = useState("");
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);
  const [task, setTask] = useState("");

  const getPageData = async () => {
    const [tab] = await chrome.tabs.query({
      active: true,
      currentWindow: true
    });

    const results = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: () => ({
        title: document.title,
        url: window.location.href,
        text: document.body.innerText
      })
    });

    return results[0].result;
  };

  const runAgent = async () => {
    try {
      setLoading(true);
      setTask("");
      setSummary("Scout is reading the page and preparing an answer...");

      const pageData = await getPageData();

      const response = await fetch("http://127.0.0.1:8000/agent", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          ...pageData,
          user_goal: input
        })
      });

      const data = await response.json();

      setTask(data.task);
      setSummary(data.result);
      setLoading(false);
    } catch (error) {
      console.error(error);
      setSummary("Something went wrong. Make sure your local Scout server is running, then try again.");
      setLoading(false);
    }
  };

  const runPageTask = async (endpoint, resultKey) => {
    try {
      setLoading(true);
      setTask("");
      setSummary("Scout is reading this page...");

      const pageData = await getPageData();

      const response = await fetch(`http://127.0.0.1:8000/${endpoint}`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(pageData)
      });

      const data = await response.json();

      setSummary(data[resultKey]);
      setLoading(false);
    } catch (error) {
      console.error(error);
      setSummary("Something went wrong. Make sure your local Scout server is running, then try again.");
      setLoading(false);
    }
  };

  return (
    <main className="app-shell">
      <section className="hero-card">
        <div className="brand-row">
          <div className="brand-mark">S</div>
          <div>
            <p className="eyebrow">Browser research assistant</p>
            <h1>Scout</h1>
          </div>
        </div>

        <p className="hero-copy">
          Ask Scout to understand the page, extract what matters, or turn it into study material.
        </p>
      </section>

      <section className="panel">
        <label className="field-label" htmlFor="goal">
          What should Scout do?
        </label>
        <textarea
          id="goal"
          className="prompt-input"
          rows="6"
          placeholder="Example: Explain this page like I am new to the topic."
          value={input}
          onChange={(e) => setInput(e.target.value)}
        />

        <button className="primary-button" onClick={runAgent} disabled={loading || !input.trim()}>
          {loading ? "Working..." : "Ask Scout"}
        </button>
      </section>

      <section className="quick-actions" aria-label="Quick actions">
        <button onClick={() => runPageTask("summarize-page", "summary")} disabled={loading}>
          <span>✦</span>
          Summarize
        </button>
        <button onClick={() => runPageTask("key-points", "key_points")} disabled={loading}>
          <span>◆</span>
          Key points
        </button>
        <button onClick={() => runPageTask("flashcards", "flashcards")} disabled={loading}>
          <span>◈</span>
          Flashcards
        </button>
      </section>

      {(summary || task || loading) && (
        <section className="response-card">
          <div className="response-header">
            <div>
              <p className="eyebrow">Result</p>
              <h2>{loading ? "Scout is thinking" : "Scout says"}</h2>
            </div>
            {loading && <div className="spinner" aria-label="Loading" />}
          </div>

          {task && (
            <div className="task-pill">
              <span>Detected task</span>
              {task}
            </div>
          )}

          <div className="response-box">
            {summary || "Your answer will appear here."}
          </div>
        </section>
      )}
    </main>
  );
}

export default App;