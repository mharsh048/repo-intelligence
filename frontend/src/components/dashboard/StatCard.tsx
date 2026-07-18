import type { LucideIcon } from "lucide-react";

interface Props {
  title: string;
  value: string;
  icon: LucideIcon;
}

const StatCard = ({ title, value, icon: Icon }: Props) => {
  return (
    <div className="rounded-xl border border-gray-200 bg-white p-5 shadow-sm transition hover:shadow-md">
      <div className="flex justify-between items-center">
        <div>
          <p className="text-sm text-gray-500">
            {title}
          </p>

          <h2 className="mt-2 text-3xl font-bold">
            {value}
          </h2>
        </div>

        <div className="rounded-lg bg-indigo-100 p-3">
          <Icon
            size={26}
            className="text-indigo-600"
          />
        </div>
      </div>
    </div>
  );
};

export default StatCard;
