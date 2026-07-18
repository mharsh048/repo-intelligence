import { NavLink } from "react-router-dom";
import {
  LayoutDashboard,
  FolderGit2,
  Search,
  Bot,
  GitBranch,
} from "lucide-react";

const menuItems = [
  {
    title: "Dashboard",
    icon: LayoutDashboard,
    path: "/",
  },
  {
    title: "Repository",
    icon: FolderGit2,
    path: "/repository/demo",
  },
  {
    title: "Semantic Search",
    icon: Search,
    path: "/repository/demo/search",
  },
  {
    title: "AI Chat",
    icon: Bot,
    path: "/repository/demo/chat",
  },
];

const Sidebar = () => {
  return (
    <aside className="flex h-full w-64 flex-col border-r border-gray-200 bg-white">
      <div className="flex items-center gap-3 border-b border-gray-200 p-6">
        <GitBranch size={30} />
        <div>
          <h1 className="text-lg font-bold text-gray-900">
            Repo Intelligence
          </h1>
          <p className="text-xs text-gray-500">
            AI Code Assistant
          </p>
        </div>
      </div>

      <nav className="flex-1 p-4">
        <div className="space-y-2">
          {menuItems.map((item) => {
            const Icon = item.icon;

            return (
              <NavLink
                key={item.title}
                to={item.path}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded-lg px-4 py-3 transition-all ${
                    isActive
                      ? "bg-indigo-600 text-white shadow-md"
                      : "text-gray-700 hover:bg-gray-100"
                  }`
                }
              >
                <Icon size={20} />
                <span>{item.title}</span>
              </NavLink>
            );
          })}
        </div>
      </nav>

      <div className="border-t border-gray-200 p-5">
        <p className="text-xs text-gray-500">
          Repository Intelligence
        </p>
        <p className="text-sm font-semibold">
          v1.0
        </p>
      </div>
    </aside>
  );
};

export default Sidebar;
