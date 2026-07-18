export interface Repository {
  id: string;
  name: string;
  github_url: string;
  local_path: string;
  indexed: boolean;
  created_at?: string;
}

export interface RepositoryCreate {
  github_url: string;
}
