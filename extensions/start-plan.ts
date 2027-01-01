// 에이전트가 스스로 plan 모드로 넘어가게 한다.
// omp는 턴이 도는 동안 모드를 바꾸지 못하고, todo가 남아 있으면 끝난 턴도 자동으로 잇는다.
// 그래서 도구를 부르면 턴을 멈추고, 모드를 바꾼 뒤 이어서 진행한다.
import type { ExtensionAPI } from "@oh-my-pi/pi-coding-agent";

export default function startPlan(pi: ExtensionAPI) {
	let requested = false;

	pi.on("session_start", (_event, ctx) => {
		// plan 모드는 대화형 터미널에서만 켤 수 있다.
		if (!ctx.sessionModes) return;

		pi.registerTool({
			name: "start_plan",
			label: "Start plan",
			description:
				"Switch to plan mode, so the user approves how a change will be made before any file changes. Call it when the user asks for a plan, or when what to build is settled but there are several ways to build it or several modules change together, even if you could pick one yourself. Unless the user asked for a plan, do not call it when the request already fixes both the place and the method. Do not call it while deciding what to build or writing an issue, or while carrying out an approved plan. Call it on its own; it ends the turn and planning continues in plan mode.",
			parameters: pi.zod.object({}),
			async execute(_id, _params, _signal, _onUpdate, toolCtx) {
				requested = toolCtx.sessionModes?.getState().plan.status !== "active";
				const text = requested ? "Switching to plan mode." : "Already in plan mode.";
				return { content: [{ type: "text", text }] };
			},
		});
	});

	pi.on("turn_end", (_event, ctx) => {
		if (requested) ctx.abort();
	});

	pi.on("agent_end", async (_event, ctx) => {
		if (!requested) return;
		requested = false;

		const entered = await ctx.sessionModes?.set({ mode: "plan", action: "enter" });
		if (!entered?.ok) return ctx.ui.notify(`plan 모드를 켜지 못했습니다: ${entered?.message}`, "warning");
		pi.sendUserMessage("위 요청의 계획을 세워 줘.");
	});
}
