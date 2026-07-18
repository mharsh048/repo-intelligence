import api from "./api";

export const askRepository = async (
    repositoryId: string,
    question: string,
) => {

    const response = await api.post(
        `/repositories/${repositoryId}/ask`,
        {
            question,
        },
    );

    return response.data;
};
