"use client";
import {useEffect,useState} from "react"; import {listContracts} from "../services/contractService";
export function useContracts(token:string){const [data,setData]=useState<unknown[]>([]);const [error,setError]=useState<string|null>(null);useEffect(()=>{let live=true;listContracts(token).then(x=>{if(live)setData(x)}).catch(e=>{if(live)setError(e.message)});return()=>{live=false}},[token]);return {data,error};}
