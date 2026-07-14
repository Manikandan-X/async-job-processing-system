export interface EmailSimulationPayload {
  recipient: string;
  subject: string;
  body: string;
}

export interface ReportGenerationPayload {
  report_name: string;
}

export interface FileProcessingPayload {
  file_name: string;
}

export interface DataTransformationPayload {
  records: number;
}

export type PayloadByType = {
  email_simulation: EmailSimulationPayload;
  report_generation: ReportGenerationPayload;
  file_processing: FileProcessingPayload;
  data_transformation: DataTransformationPayload;
};