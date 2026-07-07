"use client";

import { useState } from "react";
import { itemsApi, ApiError } from "@/lib/api";
import type { Item } from "@/lib/api";
import styles from "./ItemCard.module.css";

interface Props {
  item: Item;
  onDeleted: (id: string) => void;
}

export default function ItemCard({ item, onDeleted }: Props) {
  const [deleting, setDeleting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleDelete = async () => {
    if (!confirm(`Delete "${item.name}"?`)) return;
    try {
      setDeleting(true);
      setError(null);
      await itemsApi.delete(item.id);
      onDeleted(item.id);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Delete failed.");
      setDeleting(false);
    }
  };

  return (
    <li className={styles.card}>
      <div className={styles.content}>
        <p className={styles.name}>{item.name}</p>
        {item.description && <p className={styles.description}>{item.description}</p>}
        <p className={styles.meta}>
          Created {new Date(item.created_at).toLocaleDateString()}
        </p>
        {error && <p className={styles.error}>{error}</p>}
      </div>
      <button
        className={styles.deleteBtn}
        onClick={handleDelete}
        disabled={deleting}
        aria-label={`Delete ${item.name}`}
      >
        {deleting ? "…" : "✕"}
      </button>
    </li>
  );
}
