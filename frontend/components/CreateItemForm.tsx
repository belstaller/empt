"use client";

import { useState } from "react";
import type { FormEvent } from "react";
import { itemsApi, ApiError } from "@/lib/api";
import type { Item } from "@/lib/api";
import styles from "./CreateItemForm.module.css";

interface Props {
  onCreated: (item: Item) => void;
}

export default function CreateItemForm({ onCreated }: Props) {
  const [name, setName] = useState("");
  const [description, setDescription] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    if (!name.trim()) return;

    try {
      setSubmitting(true);
      setError(null);
      const item = await itemsApi.create({ name: name.trim(), description });
      onCreated(item);
      setName("");
      setDescription("");
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to create item.");
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <form className={styles.form} onSubmit={handleSubmit} noValidate>
      <div className={styles.fields}>
        <input
          className={styles.input}
          type="text"
          placeholder="Item name *"
          value={name}
          onChange={(e) => setName(e.target.value)}
          maxLength={120}
          required
          aria-label="Item name"
        />
        <input
          className={styles.input}
          type="text"
          placeholder="Description (optional)"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          maxLength={1000}
          aria-label="Item description"
        />
        <button
          className={styles.button}
          type="submit"
          disabled={submitting || !name.trim()}
        >
          {submitting ? "Adding…" : "Add Item"}
        </button>
      </div>
      {error && <p className={styles.error}>{error}</p>}
    </form>
  );
}
