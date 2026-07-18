import api from "./api";

export const semanticSearch = async (
    repositoryId: string,
    query: string,
) => {

    const response = await api.post(
        `/repositories/${repositoryId}/search`,
        {
            query,
        },
    );

    return response.data;
};
