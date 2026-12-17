var registered;
async function openPaper(win){
 try{
 const items=win.ZoteroPane.getSelectedItems();
 if(items.length!==1)throw Error("请选中一篇论文或一个 PDF 附件");
 const item=items[0];
 const pdf=item.isAttachment()?item:await item.getBestAttachment();
 if(!pdf||!pdf.isPDFAttachment())throw Error("请展开文献，直接选择 PDF 附件");
 const path=await pdf.getFilePathAsync();
 if(!path)throw Error("本地未找到附件，请先下载 PDF");
 await Zotero.Utilities.Internal.exec(PYTHONW,[BRIDGE,path]);
 }catch(e){win.alert("论文翻译器："+e.message)}

}
function startup({id}){
 registered=Zotero.MenuManager.registerMenu({menuID:'gao-paper-translator-v2',pluginID:id,target:'main/library/item',menus:[{
 menuType:'menuitem',
 onShowing(event,ctx){ctx.menuElem.setAttribute('label','用论文翻译器 V2.0 打开');ctx.setVisible(true);},
 onCommand(event,ctx){return openPaper(ctx.menuElem.ownerGlobal||Zotero.getMainWindow());}
 }]});
 if(!registered)Zotero.logError(new Error('PaperBridge menu registration failed'));
}
function shutdown(){if(registered) Zotero.MenuManager.unregisterMenu(registered)}
function install(){}
function uninstall(){}
