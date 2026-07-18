import { useState } from "react";
import { GitBranch } from "lucide-react";

import Button from "../ui/Button";
import { createRepository } from "../../services/repository";

const RepositoryImport = () => {
  const [githubUrl, setGithubUrl] = useState("");
  const [loading, setLoading] = useState(false);

  const handleImport = async () => {
    console.log("Button clicked");

    if (!githubUrl.trim()) {
      console.log("Empty URL");
      return;
    }

    try {
      setLoading(true);

      console.log("Calling backend...");

      const repository = await createRepository({
        github_url: githubUrl,
      });

      console.log("Repository:", repository);

      alert("Repository cloned successfully!");
    } catch (error) {
      console.error("Clone failed:", error);
      alert("Failed to clone repository.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="rounded-xl border bg-white p-6 shadow-sm">
      <div className="mb-6 flex items-center gap-3">
        <GitBranch size={28} />

        <div>
          <h2 className="text-xl font-semibold">
            Import GitHub Repository
          </h2>

          <p className="text-sm text-gray-500">
            Clone a public repository into Repo Intelligence.
          </p>
        </div>
      </div>

      <input
        type="text"
        value={githubUrl}
        onChange={(e) => setGithubUrl(e.target.value)}
        placeholder="https://github.com/username/repository"
        className="mb-4 w-full rounded-lg border border-gray-300 px-4 py-3 outline-none focus:border-indigo-500"
      />

      <Button loading={loading} onClick={handleImport}>
        Clone Repository
      </Button>
    </div>
  );
};

export default RepositoryImport;
