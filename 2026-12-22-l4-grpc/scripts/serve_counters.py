"""`vllm serve`, printing the engine's Beam graph counters when the gRPC server stops: gRPC has no route for them.

Not part of any PR. The server's code and settings are unchanged.
"""
import asyncio
import json

if __name__ == "__main__":  # vLLM's engine processes import this file again; they get nothing extra
    import vllm_gr.entrypoints.cli.serve  # noqa: F401  # first, as `vllm serve --gr` does
    from vllm.entrypoints.cli.main import main
    from vllm.entrypoints.launchers import grpc_server

    drain = grpc_server._drain_and_stop

    async def print_counters(server, async_llm, *args):
        try:
            stats = await asyncio.wait_for(async_llm.collective_rpc("get_gr_beam_graph_runtime_stats"), 60)
            print("PRD2-COUNTERS " + json.dumps(stats, default=str), flush=True)
        except Exception as exc:  # evidence only
            print(f"PRD2-COUNTERS-ERROR {type(exc).__name__}: {exc}", flush=True)
        await drain(server, async_llm, *args)

    grpc_server._drain_and_stop = print_counters
    main()
