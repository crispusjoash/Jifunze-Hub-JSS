// Optional Android asset reader; browsers retain their normal fetch path.
(function(){
 window.ictlLoadJSON=async function(path){
  const url=new URL(path,document.baseURI);
  const asset=url.pathname.replace(/^\//,'');
  const cap=window.Capacitor;
  if(cap?.getPlatform?.()==='android'&&cap.isPluginAvailable?.('NativeLessonData')&&url.origin===location.origin&&/^content\/[a-zA-Z0-9_./-]+\.json$/.test(asset)&&!asset.includes('..')){
   try{const result=await cap.nativePromise('NativeLessonData','readJSON',{file:asset});return JSON.parse(result.data)}
   catch(error){console.warn('Native lesson reader unavailable; using local web assets.',error)}
  }
  const response=await fetch(url.href);if(!response.ok)throw new Error('Unable to load lesson ('+response.status+'): '+asset);return response.json();
 };
})();
