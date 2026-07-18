import { useState } from "react";
import RepositoryImport from "../components/repository/RepositoryImport";

import {
  FolderGit2,
  Bot,
  Database,
  FileCode2,
  GitBranch,
  Upload,
  FolderOpen,
} from "lucide-react";

import Card from "../components/ui/Card";
import StatCard from "../components/dashboard/StatCard";

const Dashboard = () => {
  const [showImport, setShowImport] = useState(false);

  return (
    <div className="min-h-full bg-gray-50 p-8">
      {/* Header */}
      <div className="mb-8 flex items-center justify-between">
        <div>
          <h1 className="text-4xl font-bold text-gray-900">
            Welcome Back 👋
          </h1>

          <p className="mt-2 text-gray-500">
            Manage repositories, perform semantic search and chat with your
            codebase using AI.
          </p>
        </div>

        <button
          onClick={() => setShowImport(!showImport)}
          className="rounded-xl bg-indigo-600 px-6 py-3 font-medium text-white transition hover:bg-indigo-700"
        >
          {showImport ? "Close" : "+ New Repository"}
        </button>
      </div>

      {/* Repository Import */}
      {showImport && (
        <div className="mb-8">
          <RepositoryImport />
        </div>
      )}

      {/* Statistics */}
      <div className="grid grid-cols-1 gap-6 md:grid-cols-2 xl:grid-cols-4">
        <StatCard
          title="Repositories"
          value="12"
          icon={FolderGit2}
        />

        <StatCard
          title="AI Chats"
          value="34"
          icon={Bot}
        />

        <StatCard
          title="Indexed Files"
          value="1,520"
          icon={FileCode2}
        />

        <StatCard
          title="Embeddings"
          value="58K"
          icon={Database}
        />
      </div>

      {/* Main Content */}
      <div className="mt-8 grid grid-cols-1 gap-6 xl:grid-cols-3">
        {/* Recent Repositories */}
        <Card title="Recent Repositories">
          <div className="space-y-4">
            {[
              "Repo Intelligence",
              "AI Interview Assistant",
              "Weather Forecast API",
              "Document Intelligence",
            ].map((repo) => (
              <div
                key={repo}
                className="flex items-center justify-between rounded-lg border border-gray-200 p-4 transition hover:bg-gray-50"
              >
                <div className="flex items-center gap-3">
                  <FolderGit2
                    className="text-indigo-600"
                    size={20}
                  />

                  <div>
                    <p className="font-medium text-gray-900">
                      {repo}
                    </p>

                    <p className="text-sm text-gray-500">
                      Indexed successfully
                    </p>
                  </div>
                </div>

                <button className="rounded-lg border px-3 py-1 text-sm transition hover:bg-gray-100">
                  Open
                </button>
              </div>
            ))}
          </div>
        </Card>

        {/* AI Activity */}
        <Card title="Recent AI Activity">
          <div className="space-y-5">
            {[
              "Generated repository summary",
              "Indexed 324 source files",
              "Semantic search completed",
              "AI chat answered successfully",
              "Repository synced",
            ].map((activity) => (
              <div
                key={activity}
                className="flex items-center gap-3"
              >
                <div className="h-3 w-3 rounded-full bg-green-500" />

                <p className="text-gray-700">
                  {activity}
                </p>
              </div>
            ))}
          </div>
        </Card>

        {/* Quick Actions */}
        <Card title="Quick Actions">
          <div className="grid gap-4">
            <button
              onClick={() => setShowImport(true)}
              className="flex items-center gap-3 rounded-xl border border-gray-200 p-4 transition hover:bg-gray-100"
            >
              <GitBranch size={20} />
              Import GitHub Repository
            </button>

            <button className="flex items-center gap-3 rounded-xl border border-gray-200 p-4 transition hover:bg-gray-100">
              <Upload size={20} />
              Upload ZIP Repository
            </button>

            <button className="flex items-center gap-3 rounded-xl border border-gray-200 p-4 transition hover:bg-gray-100">
              <FolderOpen size={20} />
              Open Existing Repository
            </button>
          </div>
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;
