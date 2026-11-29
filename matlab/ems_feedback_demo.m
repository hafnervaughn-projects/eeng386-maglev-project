% Original ideal EMS dynamics, not a production Linimo controller model.
% Same normalized model as analysis/backbone/ems_dynamics.py; base MATLAB only.
% See docs/backbone/SIMULATION.md for source, assumptions and claim boundaries.
clear; close all; clc;
d0=.008; g0=9.81; scale=sqrt(d0/g0);
tau=linspace(0,4,1601)'; y0=[1.025;0];
opts=odeset('RelTol',1e-11,'AbsTol',1e-13,'MaxStep',.01,'Events',@domainExit);
closed=ode45(@(t,y) model(t,y,true),[0,4],y0,opts);
open=ode45(@(t,y) model(t,y,false),[0,4],y0,opts);
yc=deval(closed,tau)'; current=min(1.5,max(0,1+2*(yc(:,1)-1)+2*yc(:,2)));
yo=nan(size(tau)); valid=tau<=open.x(end); yy=deval(open,tau(valid));yo(valid)=yy(1,:)';
assert(max(abs(model(0,[1;0],false)))<1e-12);
assert(abs(yc(end,1)-1)<.004);
scriptDir=fileparts(mfilename('fullpath'));
root=fileparts(scriptDir); outDir=fullfile(root,'figures','backbone');
if ~exist(outDir,'dir'),mkdir(outDir);end
% Independent cross-language check against the Python numerical output.
ref=readtable(fullfile(outDir,'time_response.csv'));
assert(max(abs(ref.tau-tau))<1e-12);
errorMm=max(abs(yc(:,1)*d0*1000-ref.feedback_gap_mm));
assert(errorMm<1e-7,'MATLAB/Python response mismatch');
fig=figure('Visible','off','Color','w','Position',[100,100,1200,480]);
tiledlayout(1,2);
nexttile;plot(tau*scale*1000,yo*d0*1000,'LineWidth',2,'Color',[.941 .471 .196]);hold on;
plot(tau*scale*1000,yc(:,1)*d0*1000,'LineWidth',2,'Color',[.031 .498 .549]);yline(8,'k--');
xlabel('Time (ms; mapped to 8 mm reference)');ylabel('Each air gap (mm)');grid on;
legend('Fixed current (stopped at model cutoff)','Illustrative ideal-current feedback','Reference gap','Location','northwest');
nexttile;plot(tau*scale*1000,current,'LineWidth',2,'Color',[.031 .498 .549]);hold on;yline(1,'k--');
xlabel('Time (ms; mapped to 8 mm reference)');ylabel('Commanded current / reference current');grid on;
sgtitle('Original ideal EMS simulation - not a Linimo controller model','Color',[.082 .165 .220]);
set(findall(fig,'Type','axes'),'Color','w','XColor','k','YColor','k');
set(findall(fig,'Type','text'),'Color','k');
set(findall(fig,'Type','legend'),'Color','w','TextColor','k');
exportgraphics(fig,fullfile(outDir,'matlab_feedback_response.png'),'Resolution',180);
writetable(table(tau,tau*scale*1000,yc(:,1)*d0*1000,current,yo*d0*1000,...
 'VariableNames',{'tau','reference_time_ms','feedback_gap_mm','feedback_current_ratio','open_loop_gap_mm'}),...
 fullfile(outDir,'matlab_time_response.csv'));
receipt=struct('cross_language_check_passed',true,'max_feedback_gap_difference_mm',errorMm,...
 'matlab_version',version,'claim_boundary','Ideal instantaneous-current illustration, not production validation');
fid=fopen(fullfile(outDir,'matlab_validation.json'),'w');
fprintf(fid,'%s',jsonencode(receipt,PrettyPrint=true));fclose(fid);
fprintf('MATLAB/Python cross-check passed: maximum gap difference %.3g mm\n',errorMm);

function dy=model(~,y,feedback)
if feedback,u=min(1.5,max(0,1+2*(y(1)-1)+2*y(2)));else,u=1;end
dy=[y(2);1-u^2/y(1)^2];
end
function [value,isterminal,direction]=domainExit(~,y)
value=min(y(1)-.5,1.5-y(1));isterminal=1;direction=-1;
end
