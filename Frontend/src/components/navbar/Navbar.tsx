import { Link, NavLink } from "react-router-dom";
import { useAppSelector } from "../../store/hooks";
import Button from "../common/Button";
import '../../styles/navbar.css'

const Navbar = () => {
  const { isAuthenticated } = useAppSelector((state) => state.auth)
 

  return (
    <header>
      {/* Logo */}
      <Link
        to="/chat"
        className="logo"
      > 
        AutoPostIn
      </Link>

      {/* Navigation */}
      <div className="nav-right">
        <nav>
          {/* <NavLink to="/dashboard" className={navLinkClass}>
            Dashboard
          </NavLink> */}

          <NavLink to="/posts" className='navlinks'>
            Posts
          </NavLink>

          <NavLink to="/drafts" className="navlinks">
            Drafts
          </NavLink>
        </nav>
        {isAuthenticated ? 
          <Button label="RS"/> : <Link to="/signin" className="action-link"><span>Get Started</span></Link>
        }
      </div>

    </header>
  );
};

export default Navbar;
