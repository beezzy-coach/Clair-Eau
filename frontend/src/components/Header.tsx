      import { NavLink } from "react-router-dom";

      const LINKS = [
        { to: "/", label: "Rechercher" },
{ to: "/comprendre", label: "Comprendre les analyses" },
{ to: "/a-propos", label: "Les données" },
      ];

      export default function Header() {
        // TODO: À implémenter par le développeur (EAU-007) — menu burger en dessous de 640 px
        return (
          <header className="header">
            <NavLink to="/" className="logo">
              💧 Clair'Eau
            </NavLink>
            <nav>
              {LINKS.map((l) => (
                <NavLink key={l.to} to={l.to} className={({ isActive }) => (isActive ? "nav-link active" : "nav-link")}>
                  {l.label}
                </NavLink>
              ))}
            </nav>
          </header>
        );
      }
