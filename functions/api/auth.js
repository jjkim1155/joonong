// Fail closed until email provider, terms and authentication are configured.
export function onRequest(){return Response.json({error:'운영 인증 서비스 준비 중입니다.'},{status:503});}
