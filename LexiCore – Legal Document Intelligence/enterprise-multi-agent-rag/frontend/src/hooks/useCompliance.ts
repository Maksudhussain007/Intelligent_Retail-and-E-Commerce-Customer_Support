"use client";
import {useState} from "react"; import {assessCompliance} from "../services/complianceService";
export function useCompliance(token:string){const [loading,setLoading]=useState(false);const [error,setError]=useState<string|null>(null);async function assess(payload:unknown){setLoading(true);setError(null);try{return await assessCompliance(token,payload)}catch(e){setError(e instanceof Error?e.message:"Assessment failed");throw e}finally{setLoading(false)}}return {assess,loading,error};}
