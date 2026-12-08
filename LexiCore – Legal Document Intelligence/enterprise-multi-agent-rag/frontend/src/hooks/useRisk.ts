"use client";
import {useState} from "react"; import {reviewRisk} from "../services/riskService";
export function useRisk(token:string){const [loading,setLoading]=useState(false);async function run(contractId:string){setLoading(true);try{return await reviewRisk(token,contractId)}finally{setLoading(false)}}return {run,loading};}
