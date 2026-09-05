export interface Drafts {
    id: string;
    title: string;
    content: string
}

export interface DraftsState {
    drafts: Drafts[];
    
    activeDraftId: string | null;

    loading: boolean;

    error: string | null;
}