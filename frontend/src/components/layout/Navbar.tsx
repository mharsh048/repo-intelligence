import { Bell, Search } from "lucide-react";

const Navbar = () => {
  return (
    <header className="flex h-16 items-center justify-between border-b border-gray-200 bg-white px-6">
      <h2 className="text-xl font-semibold">
        Repository Intelligence
      </h2>

      <div className="flex items-center gap-4">
        <div className="flex items-center rounded-lg border border-gray-300 px-3 py-2">
          <Search size={18} className="mr-2 text-gray-400" />
          <input
            className="outline-none"
            placeholder="Search..."
          />
        </div>

        <button className="rounded-lg p-2 hover:bg-gray-100">
          <Bell size={20} />
        </button>

        <div className="flex h-10 w-10 items-center justify-center rounded-full bg-indigo-600 font-semibold text-white">
          H
        </div>
      </div>
    </header>
  );
};

export default Navbar;
