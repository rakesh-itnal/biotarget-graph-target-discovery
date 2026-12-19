import type {Association,GraphNode,GraphEdge,RankResult} from "./types";
const base=import.meta.env.VITE_API_BASE_URL??"/api/v1";
async function get<T>(path:string):Promise<T>{const response=await fetch(`${base}${path}`);if(!response.ok){const payload=await response.json().catch(()=>null);throw new Error(payload?.detail??response.statusText);}return await response.json() as T;}
export const discover=(id:string)=>get<{disease_id:string;count:number;records:Association[]}>(`/discovery/diseases/${encodeURIComponent(id)}/targets`);
export const graph=(id:string)=>get<{nodes:GraphNode[];edges:GraphEdge[];total_associations:number;metrics:Record<string,number|boolean>}>(`/graph/diseases/${encodeURIComponent(id)}`);
export const rank=(id:string)=>get<{results:RankResult[]}>(`/rank/diseases/${encodeURIComponent(id)}`);
export async function loadDemo(){const r=await fetch(`${base}/demo/load`,{method:"POST"});if(!r.ok)throw new Error("Could not load synthetic demo");return await r.json();}
