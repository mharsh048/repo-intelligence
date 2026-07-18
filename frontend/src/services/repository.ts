import api from "./api";

export interface RepositoryCreate {
    github_url: string;
}

export const createRepository = async (
    data: RepositoryCreate,
) => {
    const response = await api.post(
        "/repositories",
        data,
    );

    return response.data;
};

export const indexRepository = async (
    repositoryId: string,
) => {
    const response = await api.post(
        `/repositories/${repositoryId}/index`,
    );

    return response.data;
};

export const getSymbols = async (
    repositoryId: string,
) => {
    const response = await api.get(
        `/repositories/${repositoryId}/symbols`,
    );

    return response.data;
};
