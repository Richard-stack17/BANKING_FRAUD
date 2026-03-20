"use client";

import { useState } from "react";

interface PredictionResult {
  risk_score: number;
  fraud_flag: boolean;
}

export default function FraudForm() {
  const [amount, setAmount] = useState("");
  const [transactionsPerDay, setTransactionsPerDay] = useState("");
  const [result, setResult] = useState<PredictionResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          amount: parseFloat(amount),
          transactions_per_day: parseInt(transactionsPerDay, 10),
        }),
      });

      if (!response.ok) {
        const errData = await response.json().catch(() => null);
        throw new Error(
          errData?.detail || `Server error (${response.status})`
        );
      }

      const data: PredictionResult = await response.json();
      setResult(data);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Failed to connect to the API"
      );
    } finally {
      setLoading(false);
    }
  };

  const getRiskLevel = (score: number) => {
    if (score >= 70) return { label: "High Risk", color: "text-danger" };
    if (score >= 40)
      return { label: "Medium Risk", color: "text-yellow-400" };
    return { label: "Low Risk", color: "text-success" };
  };

  const getRiskBarColor = (score: number) => {
    if (score >= 70) return "bg-danger";
    if (score >= 40) return "bg-yellow-400";
    return "bg-success";
  };

  return (
    <div className="w-full space-y-6">
      {/* Form Card */}
      <div className="rounded-2xl border border-card-border bg-card-bg p-6 sm:p-8 shadow-lg shadow-black/20">
        <div className="mb-6">
          <h2 className="text-lg font-semibold text-foreground">
            Transaction Analysis
          </h2>
          <p className="mt-1 text-sm text-muted">
            Enter transaction details to assess fraud risk
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-5">
          {/* Amount Input */}
          <div>
            <label
              htmlFor="amount"
              className="mb-2 block text-sm font-medium text-foreground/80"
            >
              Transaction Amount (USD)
            </label>
            <div className="relative">
              <span className="pointer-events-none absolute left-4 top-1/2 -translate-y-1/2 text-muted text-sm">
                $
              </span>
              <input
                id="amount"
                type="number"
                min="0.01"
                step="0.01"
                required
                placeholder="0.00"
                value={amount}
                onChange={(e) => setAmount(e.target.value)}
                className="w-full rounded-xl border border-card-border bg-background/60 py-3 pr-4 pl-8 text-foreground placeholder-muted/50 outline-none transition-all duration-200 focus:border-accent focus:ring-2 focus:ring-accent/20"
              />
            </div>
          </div>

          {/* Transactions Per Day Input */}
          <div>
            <label
              htmlFor="transactions_per_day"
              className="mb-2 block text-sm font-medium text-foreground/80"
            >
              Transactions per Day
            </label>
            <input
              id="transactions_per_day"
              type="number"
              min="0"
              step="1"
              required
              placeholder="e.g. 5"
              value={transactionsPerDay}
              onChange={(e) => setTransactionsPerDay(e.target.value)}
              className="w-full rounded-xl border border-card-border bg-background/60 px-4 py-3 text-foreground placeholder-muted/50 outline-none transition-all duration-200 focus:border-accent focus:ring-2 focus:ring-accent/20"
            />
          </div>

          {/* Submit Button */}
          <button
            type="submit"
            disabled={loading}
            className="relative w-full cursor-pointer rounded-xl bg-accent py-3.5 text-sm font-semibold text-white shadow-lg shadow-accent/25 transition-all duration-200 hover:bg-accent-light hover:shadow-accent/40 active:scale-[0.98] disabled:cursor-not-allowed disabled:opacity-60"
          >
            {loading ? (
              <span className="flex items-center justify-center gap-2">
                <svg
                  className="h-4 w-4 animate-spin"
                  viewBox="0 0 24 24"
                  fill="none"
                >
                  <circle
                    className="opacity-25"
                    cx="12"
                    cy="12"
                    r="10"
                    stroke="currentColor"
                    strokeWidth="4"
                  />
                  <path
                    className="opacity-75"
                    fill="currentColor"
                    d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"
                  />
                </svg>
                Analyzing…
              </span>
            ) : (
              "Check Risk"
            )}
          </button>
        </form>
      </div>

      {/* Error State */}
      {error && (
        <div className="animate-fade-in rounded-2xl border border-danger/30 bg-danger/10 p-5">
          <div className="flex items-start gap-3">
            <svg
              className="mt-0.5 h-5 w-5 shrink-0 text-danger"
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
              strokeWidth={2}
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                d="M12 9v3.75m9-.75a9 9 0 11-18 0 9 9 0 0118 0zm-9 3.75h.008v.008H12v-.008z"
              />
            </svg>
            <div>
              <p className="text-sm font-medium text-danger">
                Analysis Failed
              </p>
              <p className="mt-1 text-sm text-danger/80">{error}</p>
            </div>
          </div>
        </div>
      )}

      {/* Results */}
      {result && (
        <div className="animate-slide-up space-y-4">
          {/* Risk Score Card */}
          <div className="rounded-2xl border border-card-border bg-card-bg p-6 shadow-lg shadow-black/20">
            <div className="mb-4 flex items-center justify-between">
              <h3 className="text-sm font-medium text-muted uppercase tracking-wider">
                Risk Score
              </h3>
              <span
                className={`text-sm font-semibold ${getRiskLevel(result.risk_score).color}`}
              >
                {getRiskLevel(result.risk_score).label}
              </span>
            </div>

            {/* Score Display */}
            <div className="mb-4 flex items-end gap-2">
              <span className="text-5xl font-bold tabular-nums text-foreground">
                {result.risk_score}
              </span>
              <span className="mb-1 text-lg text-muted">/100</span>
            </div>

            {/* Progress Bar */}
            <div className="h-2.5 w-full overflow-hidden rounded-full bg-background/60">
              <div
                className={`h-full rounded-full transition-all duration-700 ease-out ${getRiskBarColor(result.risk_score)}`}
                style={{ width: `${result.risk_score}%` }}
              />
            </div>
          </div>

          {/* Fraud Flag Card */}
          <div
            className={`rounded-2xl border p-6 shadow-lg shadow-black/20 ${
              result.fraud_flag
                ? "border-danger/30 bg-danger/5"
                : "border-success/30 bg-success/5"
            }`}
          >
            <div className="flex items-center gap-4">
              {/* Icon */}
              <div
                className={`relative flex h-12 w-12 shrink-0 items-center justify-center rounded-full ${
                  result.fraud_flag ? "bg-danger/20" : "bg-success/20"
                }`}
              >
                {result.fraud_flag && (
                  <span className="absolute inset-0 rounded-full bg-danger/20 animate-pulse-ring" />
                )}
                {result.fraud_flag ? (
                  <svg
                    className="h-6 w-6 text-danger"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                    strokeWidth={2}
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126zM12 15.75h.007v.008H12v-.008z"
                    />
                  </svg>
                ) : (
                  <svg
                    className="h-6 w-6 text-success"
                    fill="none"
                    viewBox="0 0 24 24"
                    stroke="currentColor"
                    strokeWidth={2}
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      d="M9 12.75L11.25 15 15 9.75M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                    />
                  </svg>
                )}
              </div>

              {/* Text */}
              <div>
                <p
                  className={`text-lg font-semibold ${
                    result.fraud_flag ? "text-danger" : "text-success"
                  }`}
                >
                  {result.fraud_flag
                    ? "Fraud Detected"
                    : "Transaction is Safe"}
                </p>
                <p className="mt-0.5 text-sm text-muted">
                  {result.fraud_flag
                    ? "This transaction has been flagged as potentially fraudulent"
                    : "No suspicious activity detected for this transaction"}
                </p>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
