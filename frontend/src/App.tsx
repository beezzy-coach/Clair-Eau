import { Route, Routes } from "react-router-dom";
import Header from "./components/Header";
import AboutPage from "./pages/AboutPage";
import CommunePage from "./pages/CommunePage";
import HomePage from "./pages/HomePage";
import LearnPage from "./pages/LearnPage";

export default function App() {
  return (
    <>
      <Header />
      <main className="container">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/commune/:insee" element={<CommunePage />} />
          <Route path="/comprendre" element={<LearnPage />} />
          <Route path="/a-propos" element={<AboutPage />} />
          {/* TODO: À implémenter par le développeur (EAU-001) — page 404 (path="*") */}
        </Routes>
      </main>
      <footer className="footer">
        <span>Clair'Eau · projet open source</span>
        <span>Données : Hub'Eau (eaufrance), VigiEau, API Géo</span>
      </footer>
    </>
  );
}
