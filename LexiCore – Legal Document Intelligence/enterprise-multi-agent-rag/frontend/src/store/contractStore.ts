import {create} from "zustand";
type ContractState={selectedContractId:string|null;setSelectedContractId:(id:string|null)=>void};
export const useContractStore=create<ContractState>((set)=>({selectedContractId:null,setSelectedContractId:(id)=>set({selectedContractId:id})}));
