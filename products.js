const demoPasses=[['DAY','1일 이용권',1900,'24시간'],['MONTH','월간 이용권',9000,'1개월'],['QUARTER','3개월 이용권',27000,'3개월'],['HALF','6개월 이용권',54000,'6개월']].map(([id,name,price,duration])=>({id,name,price,description:duration+' 동안 무제한 이용',recommended:id==='MONTH'}));
let productCatalog=demoPasses;
