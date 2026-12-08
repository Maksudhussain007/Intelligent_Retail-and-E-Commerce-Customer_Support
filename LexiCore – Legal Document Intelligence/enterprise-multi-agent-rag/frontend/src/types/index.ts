export type Citation={document_id?:string|null;document_name?:string|null;clause_number?:string|null;page?:number|null;chunk_id?:string|null};
export type ChatResult={answer:string;citations:Citation[];validation:{valid:boolean;reason?:string};escalation_required:boolean};
export type Matter={id:string;name:string;description:string};
export type DocumentItem={id:string;name:string;document_type:string;status:string;matter_id?:string|null;created_at:string};
