// Fail closed until authenticated order creation and PG confirmation are implemented.
export function onRequest(){return Response.json({error:'결제 서비스 준비 중입니다.'},{status:503,headers:{'Cache-Control':'no-store'}})}
