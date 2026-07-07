"use client";

import { useState, useEffect, useCallback } from "react";
import { itemsApi, ApiError } from "@/lib/api";
import type { Item } from "@/lib/api";
import CreateItemForm from "./CreateItemForm";
import ItemCard from "./ItemCard";
import styles from "./ItemList.module.css";

export default function ItemList() {
  const [items, setItems] = useState<Item[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchItems = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await itemsApi.list();
      setItems(data.items);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to load items.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchItems();
  }, [fetchItems]);

  const handleCreated = (item: Item) => {
    setItems((prev) => [...prev, item]);
  };

  const handleDeleted = (id: string) => {
    setItems((prev) => prev.filter((i) => i.id !== id));
  };

  return (
    <div className={styles.container}>
      <div className={styles.header}>
        <h2 className={styles.heading}>Items</h2>
        <span className={styles.count}>{items.length} total</span>
      </div>

      <CreateItemForm onCreated={handleCreated} />

      {loading && <p className={styles.status}>Loading…</p>}
      {error && <p className={styles.error}>{error}</p>}

      {!loading && !error && items.length === 0 && (
        <p className={styles.empty}>No items yet. Create one above!</p>
      )}

      <ul className={styles.list}>
        {items.map((item) => (
          <ItemCard key={item.id} item={item} onDeleted={handleDeleted} />
        ))}
      </ul>
    </div>
  );
}
