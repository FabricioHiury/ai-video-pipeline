import { CheckCircle2, Circle, Loader2 } from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "./ui/card";
import { cn } from "@/lib/utils";

type Status = "WAITING" | "SCRIPTING" | "GENERATING_IMAGES" | "RENDERING" | "COMPLETED" | "FAILED";

interface ProjectStatusProps {
  status: Status;
  videoUrl?: string;
}

const STEPS = [
  { id: "WAITING", label: "Queued", description: "Waiting for worker..." },
  { id: "SCRIPTING", label: "Scripting", description: "AI is writing the script..." },
  { id: "GENERATING_IMAGES", label: "Visuals", description: "Generating AI images..." },
  { id: "RENDERING", label: "Rendering", description: "Assembling final video..." },
  { id: "COMPLETED", label: "Done", description: "Video is ready!" },
];

export function ProjectStatus({ status, videoUrl }: ProjectStatusProps) {
  const currentStepIndex = STEPS.findIndex((s) => s.id === status);
  const isFailed = status === "FAILED";

  if (status === "COMPLETED" && videoUrl) {
    return (
      <div className="space-y-6">
        <Card className="border-green-900/50 bg-green-950/10">
          <CardHeader>
            <CardTitle className="text-green-400 flex items-center gap-2">
              <CheckCircle2 className="w-5 h-5" />
              Project Completed
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="aspect-video bg-black rounded-lg overflow-hidden border border-slate-800">
              <video src={videoUrl} controls className="w-full h-full" />
            </div>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (isFailed) {
    return (
      <Card className="border-red-900/50 bg-red-950/10">
        <CardHeader>
          <CardTitle className="text-red-400">Generation Failed</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-slate-400">Something went wrong during the generation process.</p>
        </CardContent>
      </Card>
    );
  }

  return (
    <div className="space-y-8">
      <div className="grid gap-4">
        {STEPS.map((step, index) => {
          const isCompleted = currentStepIndex > index;
          const isCurrent = currentStepIndex === index;
          
          return (
            <div key={step.id} className={cn(
              "flex items-center gap-4 p-4 rounded-lg border transition-colors",
              isCurrent ? "border-blue-500/50 bg-blue-950/10" : "border-transparent",
              isCompleted ? "text-slate-400" : "text-slate-200"
            )}>
              <div className="shrink-0">
                {isCompleted ? (
                  <CheckCircle2 className="w-6 h-6 text-green-500" />
                ) : isCurrent ? (
                  <Loader2 className="w-6 h-6 text-blue-500 animate-spin" />
                ) : (
                  <Circle className="w-6 h-6 text-slate-700" />
                )}
              </div>
              <div>
                <h4 className="font-medium">{step.label}</h4>
                <p className="text-sm text-slate-500">{step.description}</p>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
