import {
    BrowserRouter,
    Routes,
    Route,
} from "react-router-dom";

import Dashboard from "./pages/Dashboard";
import Repository from "./pages/Repository";
import Search from "./pages/Search";
import Chat from "./pages/Chat";
import NotFound from "./pages/NotFound";

import MainLayout from "./components/layout/MainLayout";

function App() {
    return (
        <BrowserRouter>
            <Routes>
                <Route element={<MainLayout />}>
                    <Route
                        path="/"
                        element={<Dashboard />}
                    />

                    <Route
                        path="/repository/:id"
                        element={<Repository />}
                    />

                    <Route
                        path="/repository/:id/search"
                        element={<Search />}
                    />

                    <Route
                        path="/repository/:id/chat"
                        element={<Chat />}
                    />
                </Route>

                <Route
                    path="*"
                    element={<NotFound />}
                />
            </Routes>
        </BrowserRouter>
    );
}

export default App;
