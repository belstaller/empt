import ItemList from "@/components/ItemList";
import styles from "./page.module.css";

export default function HomePage() {
  return (
    <main className={styles.main}>
      <header className={styles.header}>
        <h1 className={styles.title}>boilerplate project test</h1>
        <p className={styles.subtitle}>
          A production-ready scaffold — Next.js · Python · FastAPI · Clean Architecture
        </p>
      </header>

      <section className={styles.section}>
        <ItemList />
      </section>

      <footer className={styles.footer}>
        <p>
          API docs available at{" "}
          <a
            href="http://localhost:8000/docs"
            target="_blank"
            rel="noopener noreferrer"
          >
            http://localhost:8000/docs
          </a>
        </p>
      </footer>
    </main>
  );
}
