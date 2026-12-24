(()=>{var Ru=Object.defineProperty;var Iu=(i,t)=>{for(var e in t)Ru(i,e,{get:t[e],enumerable:!0})};var hl={};Iu(hl,{ELENCO:()=>Ut,FORMA:()=>Yi,Filme:()=>yr,GESTO:()=>Rs,ROSTO:()=>vr,caminha:()=>_g,corpos:()=>ll,desenha:()=>vg,filme:()=>gg,sobe:()=>xg});/**
 * @license
 * Copyright 2010-2026 Three.js Authors
 * SPDX-License-Identifier: MIT
 */var Zl=0,dc=1,Jl=2;var Gi=1,$l=2,vs=3,On=0,Je=1,hn=2,ki=0,Ms=1,pc=2,mc=3,gc=4,Kl=5;var Vi=100,Ql=101,jl=102,th=103,eh=104,nh=200,ih=201,sh=202,rh=203,_c=204,xc=205,ah=206,oh=207,ch=208,lh=209,hh=210,uh=211,fh=212,dh=213,ph=214,na=0,ia=1,sa=2,hs=3,ra=4,aa=5,oa=6,ca=7,vc=0,mh=1,gh=2,Jn=0,Mc=1,yc=2,bc=3,Sc=4,Tc=5,wc=6,er=7;var Ac=300,ci=301,Ai=302,nr=303,ir=304,xi=1e3,bn=1001,la=1002,Ne=1003,Da=1004;var Ec=1005;var Ve=1006,_h=1007;var li=1008;var un=1009,Cc=1010,Rc=1011,ys=1012,Na=1013,Bn=1014,An=1015,zn=1016,Ua=1017,Fa=1018,Hi=1020,Ic=35902,Pc=35899,Lc=1021,Dc=1022,Gn=1023,Xn=1026,$n=1027,Nc=1028,Oa=1029,Ei=1030,Ba=1031;var za=1033,sr=33776,rr=33777,ar=33778,or=33779,Ga=35840,ka=35841,Va=35842,Ha=35843,Wa=36196,qa=37492,Xa=37496,Ya=37488,Za=37489,cr=37490,Ja=37491,$a=37808,Ka=37809,Qa=37810,ja=37811,to=37812,eo=37813,no=37814,io=37815,so=37816,ro=37817,ao=37818,oo=37819,co=37820,lo=37821,ho=36492,uo=36494,fo=36495,po=36283,mo=36284,lr=36285,go=36286;var Os=2300,ha=2301,ta=2302,ac=2303,oc=2400,cc=2401,lc=2402;var xh=3200;var _o=0,vh=1,hi="",mn="srgb",Fn="srgb-linear",Bs="linear",we="srgb";var ea=7680;var Mh=519,yh=512,bh=513,Sh=514,Uc=515,Th=516,wh=517,Fc=518,Oc=519,Ah=35044;var Bc="300 es",Sn=2e3,us=2001;function Pu(i){for(let t=i.length-1;t>=0;--t)if(i[t]>=65535)return!0;return!1}var Lu={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(Lu.Float16Array=Float16Array);function Du(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function zs(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function Eh(){let i=zs("canvas");return i.style.display="block",i}var bl={},fs=null;function zc(...i){let t="THREE."+i.shift();fs?fs("log",t,...i):console.log(t,...i)}function Ch(i){let t=i[0];if(typeof t=="string"&&t.startsWith("TSL:")){let e=i[1];e&&e.isStackTrace?i[0]+=" "+e.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function Qt(...i){i=Ch(i);let t="THREE."+i.shift();if(fs)fs("warn",t,...i);else{let e=i[0];e&&e.isStackTrace?console.warn(e.getError(t)):console.warn(t,...i)}}function Jt(...i){i=Ch(i);let t="THREE."+i.shift();if(fs)fs("error",t,...i);else{let e=i[0];e&&e.isStackTrace?console.error(e.getError(t)):console.error(t,...i)}}function Tn(...i){let t=i.join(" ");t in bl||(bl[t]=!0,Qt(...i))}function Rh(i,t,e){return new Promise(function(n,s){function r(){switch(i.clientWaitSync(t,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:s();break;case i.TIMEOUT_EXPIRED:setTimeout(r,e);break;default:n()}}setTimeout(r,e)})}var Ih={[na]:na,[sa]:oa,[ra]:ra,[hs]:aa,[ia]:ia,[oa]:sa,[ca]:ca,[aa]:hs},Yn=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[t]===void 0&&(n[t]=[]),n[t].indexOf(e)===-1&&n[t].push(e)}hasEventListener(t,e){let n=this._listeners;return n===void 0?!1:n[t]!==void 0&&n[t].indexOf(e)!==-1}removeEventListener(t,e){let n=this._listeners;if(n===void 0)return;let s=n[t];if(s!==void 0){let r=s.indexOf(e);r!==-1&&s.splice(r,1)}}dispatchEvent(t){let e=this._listeners;if(e===void 0)return;let n=e[t.type];if(n!==void 0){t.target=this;let s=n.slice(0);for(let r=0,a=s.length;r<a;r++)s[r].call(this,t);t.target=null}}},Qe=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var Fo=Math.PI/180,ua=180/Math.PI;function hr(){let i=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(Qe[i&255]+Qe[i>>8&255]+Qe[i>>16&255]+Qe[i>>24&255]+"-"+Qe[t&255]+Qe[t>>8&255]+"-"+Qe[t>>16&15|64]+Qe[t>>24&255]+"-"+Qe[e&63|128]+Qe[e>>8&255]+"-"+Qe[e>>16&255]+Qe[e>>24&255]+Qe[n&255]+Qe[n>>8&255]+Qe[n>>16&255]+Qe[n>>24&255]).toLowerCase()}function pe(i,t,e){return Math.max(t,Math.min(e,i))}function Nu(i,t){return(i%t+t)%t}function Oo(i,t,e){return(1-e)*i+e*t}function xo(i){return Math.pow(2,Math.floor(Math.log2(i)))}function Gc(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function Uu(i,t){if(t.constructor===Float32Array||typeof Float16Array<"u"&&t.constructor===Float16Array)return i;let e=Gc(t);if(e===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/e,-1)}function Fu(i,t){if(t.constructor===Float32Array||typeof Float16Array<"u"&&t.constructor===Float16Array)return i;let e=Gc(t);if(e===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*e)}var he=class{static{this.prototype.isVector2=!0}constructor(t=0,e=0){this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("THREE.Vector2: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,n=this.y,s=t.elements;return this.x=s[0]*e+s[3]*n+s[6],this.y=s[1]*e+s[4]*n+s[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=pe(this.x,t.x,e.x),this.y=pe(this.y,t.y,e.y),this}clampScalar(t,e){return this.x=pe(this.x,t,e),this.y=pe(this.y,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(pe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(pe(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y;return e*e+n*n}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let n=Math.cos(e),s=Math.sin(e),r=this.x-t.x,a=this.y-t.y;return this.x=r*n-a*s+t.x,this.y=r*s+a*n+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},Be=class{constructor(t=0,e=0,n=0,s=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=n,this._w=s}static slerpFlat(t,e,n,s,r,a,o){let c=n[s+0],l=n[s+1],h=n[s+2],p=n[s+3],u=r[a+0],m=r[a+1],g=r[a+2],x=r[a+3];if(p!==x||c!==u||l!==m||h!==g){let d=c*u+l*m+h*g+p*x;d<0&&(u=-u,m=-m,g=-g,x=-x,d=-d);let f=1-o;if(d<.9995){let M=Math.acos(d),A=Math.sin(M);f=Math.sin(f*M)/A,o=Math.sin(o*M)/A,c=c*f+u*o,l=l*f+m*o,h=h*f+g*o,p=p*f+x*o}else{c=c*f+u*o,l=l*f+m*o,h=h*f+g*o,p=p*f+x*o;let M=1/Math.sqrt(c*c+l*l+h*h+p*p);c*=M,l*=M,h*=M,p*=M}}t[e]=c,t[e+1]=l,t[e+2]=h,t[e+3]=p}static multiplyQuaternionsFlat(t,e,n,s,r,a){let o=n[s],c=n[s+1],l=n[s+2],h=n[s+3],p=r[a],u=r[a+1],m=r[a+2],g=r[a+3];return t[e]=o*g+h*p+c*m-l*u,t[e+1]=c*g+h*u+l*p-o*m,t[e+2]=l*g+h*m+o*u-c*p,t[e+3]=h*g-o*p-c*u-l*m,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,n,s){return this._x=t,this._y=e,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let n=t._x,s=t._y,r=t._z,a=t._order,o=Math.cos,c=Math.sin,l=o(n/2),h=o(s/2),p=o(r/2),u=c(n/2),m=c(s/2),g=c(r/2);switch(a){case"XYZ":this._x=u*h*p+l*m*g,this._y=l*m*p-u*h*g,this._z=l*h*g+u*m*p,this._w=l*h*p-u*m*g;break;case"YXZ":this._x=u*h*p+l*m*g,this._y=l*m*p-u*h*g,this._z=l*h*g-u*m*p,this._w=l*h*p+u*m*g;break;case"ZXY":this._x=u*h*p-l*m*g,this._y=l*m*p+u*h*g,this._z=l*h*g+u*m*p,this._w=l*h*p-u*m*g;break;case"ZYX":this._x=u*h*p-l*m*g,this._y=l*m*p+u*h*g,this._z=l*h*g-u*m*p,this._w=l*h*p+u*m*g;break;case"YZX":this._x=u*h*p+l*m*g,this._y=l*m*p+u*h*g,this._z=l*h*g-u*m*p,this._w=l*h*p-u*m*g;break;case"XZY":this._x=u*h*p-l*m*g,this._y=l*m*p-u*h*g,this._z=l*h*g+u*m*p,this._w=l*h*p+u*m*g;break;default:Qt("Quaternion: .setFromEuler() encountered an unknown order: "+a)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let n=e/2,s=Math.sin(n);return this._x=t.x*s,this._y=t.y*s,this._z=t.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,n=e[0],s=e[4],r=e[8],a=e[1],o=e[5],c=e[9],l=e[2],h=e[6],p=e[10],u=n+o+p;if(u>0){let m=.5/Math.sqrt(u+1);this._w=.25/m,this._x=(h-c)*m,this._y=(r-l)*m,this._z=(a-s)*m}else if(n>o&&n>p){let m=2*Math.sqrt(1+n-o-p);this._w=(h-c)/m,this._x=.25*m,this._y=(s+a)/m,this._z=(r+l)/m}else if(o>p){let m=2*Math.sqrt(1+o-n-p);this._w=(r-l)/m,this._x=(s+a)/m,this._y=.25*m,this._z=(c+h)/m}else{let m=2*Math.sqrt(1+p-n-o);this._w=(a-s)/m,this._x=(r+l)/m,this._y=(c+h)/m,this._z=.25*m}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let n=t.dot(e)+1;return n<1e-8?(n=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=n):(this._x=0,this._y=-t.z,this._z=t.y,this._w=n)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=n),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs(pe(this.dot(t),-1,1)))}rotateTowards(t,e){let n=this.angleTo(t);if(n===0)return this;let s=Math.min(1,e/n);return this.slerp(t,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let n=t._x,s=t._y,r=t._z,a=t._w,o=e._x,c=e._y,l=e._z,h=e._w;return this._x=n*h+a*o+s*l-r*c,this._y=s*h+a*c+r*o-n*l,this._z=r*h+a*l+n*c-s*o,this._w=a*h-n*o-s*c-r*l,this._onChangeCallback(),this}slerp(t,e){let n=t._x,s=t._y,r=t._z,a=t._w,o=this.dot(t);o<0&&(n=-n,s=-s,r=-r,a=-a,o=-o);let c=1-e;if(o<.9995){let l=Math.acos(o),h=Math.sin(l);c=Math.sin(c*l)/h,e=Math.sin(e*l)/h,this._x=this._x*c+n*e,this._y=this._y*c+s*e,this._z=this._z*c+r*e,this._w=this._w*c+a*e,this._onChangeCallback()}else this._x=this._x*c+n*e,this._y=this._y*c+s*e,this._z=this._z*c+r*e,this._w=this._w*c+a*e,this.normalize();return this}slerpQuaternions(t,e,n){return this.copy(t).slerp(e,n)}random(){let t=2*Math.PI*Math.random(),e=2*Math.PI*Math.random(),n=Math.random(),s=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(s*Math.sin(t),s*Math.cos(t),r*Math.sin(e),r*Math.cos(e))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},J=class{static{this.prototype.isVector3=!0}constructor(t=0,e=0,n=0){this.x=t,this.y=e,this.z=n}set(t,e,n){return n===void 0&&(n=this.z),this.x=t,this.y=e,this.z=n,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("THREE.Vector3: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(Sl.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(Sl.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,n=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[3]*n+r[6]*s,this.y=r[1]*e+r[4]*n+r[7]*s,this.z=r[2]*e+r[5]*n+r[8]*s,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,n=this.y,s=this.z,r=t.elements,a=1/(r[3]*e+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*e+r[4]*n+r[8]*s+r[12])*a,this.y=(r[1]*e+r[5]*n+r[9]*s+r[13])*a,this.z=(r[2]*e+r[6]*n+r[10]*s+r[14])*a,this}applyQuaternion(t){let e=this.x,n=this.y,s=this.z,r=t.x,a=t.y,o=t.z,c=t.w,l=2*(a*s-o*n),h=2*(o*e-r*s),p=2*(r*n-a*e);return this.x=e+c*l+a*p-o*h,this.y=n+c*h+o*l-r*p,this.z=s+c*p+r*h-a*l,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,n=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[4]*n+r[8]*s,this.y=r[1]*e+r[5]*n+r[9]*s,this.z=r[2]*e+r[6]*n+r[10]*s,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=pe(this.x,t.x,e.x),this.y=pe(this.y,t.y,e.y),this.z=pe(this.z,t.z,e.z),this}clampScalar(t,e){return this.x=pe(this.x,t,e),this.y=pe(this.y,t,e),this.z=pe(this.z,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(pe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let n=t.x,s=t.y,r=t.z,a=e.x,o=e.y,c=e.z;return this.x=s*c-r*o,this.y=r*a-n*c,this.z=n*o-s*a,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let n=t.dot(this)/e;return this.copy(t).multiplyScalar(n)}projectOnPlane(t){return Bo.copy(this).projectOnVector(t),this.sub(Bo)}reflect(t){return this.sub(Bo.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(pe(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y,s=this.z-t.z;return e*e+n*n+s*s}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,n){let s=Math.sin(e)*t;return this.x=s*Math.sin(n),this.y=Math.cos(e)*t,this.z=s*Math.cos(n),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,n){return this.x=t*Math.sin(e),this.y=n,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),n=this.setFromMatrixColumn(t,1).length(),s=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=n,this.z=s,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=Math.random()*Math.PI*2,e=Math.random()*2-1,n=Math.sqrt(1-e*e);return this.x=n*Math.cos(t),this.y=e,this.z=n*Math.sin(t),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Bo=new J,Sl=new Be,te=class{static{this.prototype.isMatrix3=!0}constructor(t,e,n,s,r,a,o,c,l){this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,n,s,r,a,o,c,l)}set(t,e,n,s,r,a,o,c,l){let h=this.elements;return h[0]=t,h[1]=s,h[2]=o,h[3]=e,h[4]=r,h[5]=c,h[6]=n,h[7]=a,h[8]=l,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],this}extractBasis(t,e,n){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,s=e.elements,r=this.elements,a=n[0],o=n[3],c=n[6],l=n[1],h=n[4],p=n[7],u=n[2],m=n[5],g=n[8],x=s[0],d=s[3],f=s[6],M=s[1],A=s[4],v=s[7],I=s[2],S=s[5],_=s[8];return r[0]=a*x+o*M+c*I,r[3]=a*d+o*A+c*S,r[6]=a*f+o*v+c*_,r[1]=l*x+h*M+p*I,r[4]=l*d+h*A+p*S,r[7]=l*f+h*v+p*_,r[2]=u*x+m*M+g*I,r[5]=u*d+m*A+g*S,r[8]=u*f+m*v+g*_,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8];return e*a*h-e*o*l-n*r*h+n*o*c+s*r*l-s*a*c}invert(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8],p=h*a-o*l,u=o*c-h*r,m=l*r-a*c,g=e*p+n*u+s*m;if(g===0)return this.set(0,0,0,0,0,0,0,0,0);let x=1/g;return t[0]=p*x,t[1]=(s*l-h*n)*x,t[2]=(o*n-s*a)*x,t[3]=u*x,t[4]=(h*e-s*c)*x,t[5]=(s*r-o*e)*x,t[6]=m*x,t[7]=(n*c-l*e)*x,t[8]=(a*e-n*r)*x,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,n,s,r,a,o){let c=Math.cos(r),l=Math.sin(r);return this.set(n*c,n*l,-n*(c*a+l*o)+a+t,-s*l,s*c,-s*(-l*a+c*o)+o+e,0,0,1),this}scale(t,e){return Tn("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(zo.makeScale(t,e)),this}rotate(t){return Tn("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(zo.makeRotation(-t)),this}translate(t,e){return Tn("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(zo.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,n,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,n=t.elements;for(let s=0;s<9;s++)if(e[s]!==n[s])return!1;return!0}fromArray(t,e=0){for(let n=0;n<9;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t}clone(){return new this.constructor().fromArray(this.elements)}},zo=new te,Tl=new te().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),wl=new te().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function Ou(){let i={enabled:!0,workingColorSpace:Fn,spaces:{},convert:function(s,r,a){return this.enabled===!1||r===a||!r||!a||(this.spaces[r].transfer===we&&(s.r=ri(s.r),s.g=ri(s.g),s.b=ri(s.b)),this.spaces[r].primaries!==this.spaces[a].primaries&&(s.applyMatrix3(this.spaces[r].toXYZ),s.applyMatrix3(this.spaces[a].fromXYZ)),this.spaces[a].transfer===we&&(s.r=ls(s.r),s.g=ls(s.g),s.b=ls(s.b))),s},workingToColorSpace:function(s,r){return this.convert(s,this.workingColorSpace,r)},colorSpaceToWorking:function(s,r){return this.convert(s,r,this.workingColorSpace)},getPrimaries:function(s){return this.spaces[s].primaries},getTransfer:function(s){return s===hi?Bs:this.spaces[s].transfer},getToneMappingMode:function(s){return this.spaces[s].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(s,r=this.workingColorSpace){return s.fromArray(this.spaces[r].luminanceCoefficients)},define:function(s){Object.assign(this.spaces,s)},_getMatrix:function(s,r,a){return s.copy(this.spaces[a].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(s){return this.spaces[s].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(s=this.workingColorSpace){return this.spaces[s].workingColorSpaceConfig.unpackColorSpace}},t=[.64,.33,.3,.6,.15,.06],e=[.2126,.7152,.0722],n=[.3127,.329];return i.define({[Fn]:{primaries:t,whitePoint:n,transfer:Bs,toXYZ:Tl,fromXYZ:wl,luminanceCoefficients:e,workingColorSpaceConfig:{unpackColorSpace:mn},outputColorSpaceConfig:{drawingBufferColorSpace:mn}},[mn]:{primaries:t,whitePoint:n,transfer:we,toXYZ:Tl,fromXYZ:wl,luminanceCoefficients:e,outputColorSpaceConfig:{drawingBufferColorSpace:mn}}}),i}var xe=Ou();function ri(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function ls(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var $i,fa=class{static getDataURL(t,e="image/png"){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let n;if(t instanceof HTMLCanvasElement)n=t;else{$i===void 0&&($i=zs("canvas")),$i.width=t.width,$i.height=t.height;let s=$i.getContext("2d");t instanceof ImageData?s.putImageData(t,0,0):s.drawImage(t,0,0,t.width,t.height),n=$i}return n.toDataURL(e)}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=zs("canvas");e.width=t.width,e.height=t.height;let n=e.getContext("2d");n.drawImage(t,0,0,t.width,t.height);let s=n.getImageData(0,0,t.width,t.height),r=s.data;for(let a=0;a<r.length;a++)r[a]=ri(r[a]/255)*255;return n.putImageData(s,0,0),e}else if(t.data){let e=t.data.slice(0);for(let n=0;n<e.length;n++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[n]=Math.floor(ri(e[n]/255)*255):e[n]=ri(e[n]);return{data:e,width:t.width,height:t.height}}else return Qt("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},Bu=0,ds=class{constructor(t=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:Bu++}),this.uuid=hr(),this.data=t,this.dataReady=!0,this.version=0}getSize(t){let e=this.data;return typeof HTMLVideoElement<"u"&&e instanceof HTMLVideoElement?t.set(e.videoWidth,e.videoHeight,0):typeof VideoFrame<"u"&&e instanceof VideoFrame?t.set(e.displayWidth,e.displayHeight,0):e!==null?t.set(e.width||0,e.height||0,e.depth||0):t.set(0,0,0),t}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let a=0,o=s.length;a<o;a++)s[a].isDataTexture?r.push(Go(s[a].image)):r.push(Go(s[a]))}else r=Go(s);n.url=r}return e||(t.images[this.uuid]=n),n}};function Go(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?fa.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(Qt("Texture: Unable to serialize Texture."),{})}var zu=0,ko=new J,on=class i extends Yn{constructor(t=i.DEFAULT_IMAGE,e=i.DEFAULT_MAPPING,n=bn,s=bn,r=Ve,a=li,o=Gn,c=un,l=i.DEFAULT_ANISOTROPY,h=hi){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:zu++}),this.uuid=hr(),this.name="",this.source=new ds(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=a,this.anisotropy=l,this.format=o,this.internalFormat=null,this.type=c,this.offset=new he(0,0),this.repeat=new he(1,1),this.center=new he(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new te,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=h,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(t&&t.depth&&t.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(ko).x}get height(){return this.source.getSize(ko).y}get depth(){return this.source.getSize(ko).z}get image(){return this.source.data}set image(t){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.normalized=t.normalized,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.mipmapsAutoUpdate=t.mipmapsAutoUpdate,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.renderTarget=t.renderTarget,this.isRenderTargetTexture=t.isRenderTargetTexture,this.isPMREMTexture=t.isPMREMTexture,this.isArrayTexture=t.isArrayTexture,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}setValues(t){for(let e in t){let n=t[e];if(n===void 0){Qt(`Texture.setValues(): parameter '${e}' has value of undefined.`);continue}let s=this[e];if(s===void 0){Qt(`Texture.setValues(): property '${e}' does not exist.`);continue}s&&n&&s.isVector2&&n.isVector2||s&&n&&s.isVector3&&n.isVector3||s&&n&&s.isMatrix3&&n.isMatrix3?s.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),e||(t.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==Ac)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case xi:t.x=t.x-Math.floor(t.x);break;case bn:t.x=t.x<0?0:1;break;case la:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case xi:t.y=t.y-Math.floor(t.y);break;case bn:t.y=t.y<0?0:1;break;case la:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(t){t===!0&&this.pmremVersion++}};on.DEFAULT_IMAGE=null;on.DEFAULT_MAPPING=Ac;on.DEFAULT_ANISOTROPY=1;var Re=class{static{this.prototype.isVector4=!0}constructor(t=0,e=0,n=0,s=1){this.x=t,this.y=e,this.z=n,this.w=s}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,n,s){return this.x=t,this.y=e,this.z=n,this.w=s,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("THREE.Vector4: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,n=this.y,s=this.z,r=this.w,a=t.elements;return this.x=a[0]*e+a[4]*n+a[8]*s+a[12]*r,this.y=a[1]*e+a[5]*n+a[9]*s+a[13]*r,this.z=a[2]*e+a[6]*n+a[10]*s+a[14]*r,this.w=a[3]*e+a[7]*n+a[11]*s+a[15]*r,this}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this.w/=t.w,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){let e=pe(t.w,-1,1);this.w=2*Math.acos(e);let n=Math.sqrt(1-e*e);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/n,this.y=t.y/n,this.z=t.z/n),this}setAxisAngleFromRotationMatrix(t){let e,n,s,r,c=t.elements,l=c[0],h=c[4],p=c[8],u=c[1],m=c[5],g=c[9],x=c[2],d=c[6],f=c[10];if(Math.abs(h-u)<.01&&Math.abs(p-x)<.01&&Math.abs(g-d)<.01){if(Math.abs(h+u)<.1&&Math.abs(p+x)<.1&&Math.abs(g+d)<.1&&Math.abs(l+m+f-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let A=(l+1)/2,v=(m+1)/2,I=(f+1)/2,S=(h+u)/4,_=(p+x)/4,E=(g+d)/4;return A>v&&A>I?A<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(A),s=S/n,r=_/n):v>I?v<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(v),n=S/s,r=E/s):I<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(I),n=_/r,s=E/r),this.set(n,s,r,e),this}let M=Math.sqrt((d-g)*(d-g)+(p-x)*(p-x)+(u-h)*(u-h));return Math.abs(M)<.001&&(M=1),this.x=(d-g)/M,this.y=(p-x)/M,this.z=(u-h)/M,this.w=Math.acos((l+m+f-1)/2),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this.w=e[15],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=pe(this.x,t.x,e.x),this.y=pe(this.y,t.y,e.y),this.z=pe(this.z,t.z,e.z),this.w=pe(this.w,t.w,e.w),this}clampScalar(t,e){return this.x=pe(this.x,t,e),this.y=pe(this.y,t,e),this.z=pe(this.z,t,e),this.w=pe(this.w,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(pe(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this.w=t.w+(e.w-t.w)*n,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},da=class extends Yn{constructor(t=1,e=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Ve,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=n.depth,this.scissor=new Re(0,0,t,e),this.scissorTest=!1,this.viewport=new Re(0,0,t,e),this.textures=[];let s=n.count;for(let r=0;r<s;r++)this.textures[r]=new on({width:t,height:e,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(t={}){let e={minFilter:Ve,generateMipmaps:!1,flipY:!1,internalFormat:null};t.mapping!==void 0&&(e.mapping=t.mapping),t.wrapS!==void 0&&(e.wrapS=t.wrapS),t.wrapT!==void 0&&(e.wrapT=t.wrapT),t.wrapR!==void 0&&(e.wrapR=t.wrapR),t.magFilter!==void 0&&(e.magFilter=t.magFilter),t.minFilter!==void 0&&(e.minFilter=t.minFilter),t.format!==void 0&&(e.format=t.format),t.type!==void 0&&(e.type=t.type),t.anisotropy!==void 0&&(e.anisotropy=t.anisotropy),t.colorSpace!==void 0&&(e.colorSpace=t.colorSpace),t.flipY!==void 0&&(e.flipY=t.flipY),t.generateMipmaps!==void 0&&(e.generateMipmaps=t.generateMipmaps),t.mipmapsAutoUpdate!==void 0&&(e.mipmapsAutoUpdate=t.mipmapsAutoUpdate),t.internalFormat!==void 0&&(e.internalFormat=t.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(e)}get texture(){return this.textures[0]}set texture(t){this.textures[0]=t}set depthTexture(t){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),t!==null&&t.renderTarget===null&&(t.renderTarget=this),this._depthTexture=t}get depthTexture(){return this._depthTexture}setSize(t,e,n=1){if(this.width!==t||this.height!==e||this.depth!==n){this.width=t,this.height=e,this.depth=n;for(let r=0,a=this.textures.length;r<a;r++){let o=this.textures[r],c=o.images?o.images[0]:o.image;c.width=t,c.height=e,c.depth=n,o.isData3DTexture!==!0&&(o.isArrayTexture=c.depth>1)}let s=this._depthTexture;this.textures.length===0&&s!==null&&s.renderTarget===this&&(s.image.width=t,s.image.height=e,s.image.depth=n),this.dispose()}this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.textures.length=0;for(let e=0,n=t.textures.length;e<n;e++){this.textures[e]=t.textures[e].clone(),this.textures[e].isRenderTargetTexture=!0,this.textures[e].renderTarget=this;let s=Object.assign({},t.textures[e].image);this.textures[e].source=new ds(s)}if(this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,this.resolveColorBuffer=t.resolveColorBuffer,this.resolveDepthBuffer=t.resolveDepthBuffer,this.resolveStencilBuffer=t.resolveStencilBuffer,this.storeMultisampledColorBuffer=t.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=t.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=t.storeMultisampledStencilBuffer,t.depthTexture!==null)if(t.depthTexture.renderTarget===t){let e=t.depthTexture.clone();e.renderTarget=null,this.depthTexture=e}else this.depthTexture=t.depthTexture;else this.depthTexture=null;return this.samples=t.samples,this.multiview=t.multiview,this.useArrayDepthTexture=t.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},gn=class extends da{constructor(t=1,e=1,n={}){super(t,e,n),this.isWebGLRenderTarget=!0}},Gs=class extends on{constructor(t=null,e=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:n,depth:s},this.magFilter=Ne,this.minFilter=Ne,this.wrapR=bn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(t){return super.copy(t),this.wrapR=t.wrapR,this}addLayerUpdate(t){this.layerUpdates.add(t)}clearLayerUpdates(){this.layerUpdates.clear()}};var pa=class extends on{constructor(t=null,e=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:n,depth:s},this.magFilter=Ne,this.minFilter=Ne,this.wrapR=bn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(t){return super.copy(t),this.wrapR=t.wrapR,this}};var Ce=class i{static{this.prototype.isMatrix4=!0}constructor(t,e,n,s,r,a,o,c,l,h,p,u,m,g,x,d){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,n,s,r,a,o,c,l,h,p,u,m,g,x,d)}set(t,e,n,s,r,a,o,c,l,h,p,u,m,g,x,d){let f=this.elements;return f[0]=t,f[4]=e,f[8]=n,f[12]=s,f[1]=r,f[5]=a,f[9]=o,f[13]=c,f[2]=l,f[6]=h,f[10]=p,f[14]=u,f[3]=m,f[7]=g,f[11]=x,f[15]=d,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],e[9]=n[9],e[10]=n[10],e[11]=n[11],e[12]=n[12],e[13]=n[13],e[14]=n[14],e[15]=n[15],this}copyPosition(t){let e=this.elements,n=t.elements;return e[12]=n[12],e[13]=n[13],e[14]=n[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,n){return this.determinantAffine()===0?(t.set(1,0,0),e.set(0,1,0),n.set(0,0,1),this):(t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(t,e,n){return this.set(t.x,e.x,n.x,0,t.y,e.y,n.y,0,t.z,e.z,n.z,0,0,0,0,1),this}extractRotation(t){if(t.determinantAffine()===0)return this.identity();let e=this.elements,n=t.elements,s=1/Ki.setFromMatrixColumn(t,0).length(),r=1/Ki.setFromMatrixColumn(t,1).length(),a=1/Ki.setFromMatrixColumn(t,2).length();return e[0]=n[0]*s,e[1]=n[1]*s,e[2]=n[2]*s,e[3]=0,e[4]=n[4]*r,e[5]=n[5]*r,e[6]=n[6]*r,e[7]=0,e[8]=n[8]*a,e[9]=n[9]*a,e[10]=n[10]*a,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,n=t.x,s=t.y,r=t.z,a=Math.cos(n),o=Math.sin(n),c=Math.cos(s),l=Math.sin(s),h=Math.cos(r),p=Math.sin(r);if(t.order==="XYZ"){let u=a*h,m=a*p,g=o*h,x=o*p;e[0]=c*h,e[4]=-c*p,e[8]=l,e[1]=m+g*l,e[5]=u-x*l,e[9]=-o*c,e[2]=x-u*l,e[6]=g+m*l,e[10]=a*c}else if(t.order==="YXZ"){let u=c*h,m=c*p,g=l*h,x=l*p;e[0]=u+x*o,e[4]=g*o-m,e[8]=a*l,e[1]=a*p,e[5]=a*h,e[9]=-o,e[2]=m*o-g,e[6]=x+u*o,e[10]=a*c}else if(t.order==="ZXY"){let u=c*h,m=c*p,g=l*h,x=l*p;e[0]=u-x*o,e[4]=-a*p,e[8]=g+m*o,e[1]=m+g*o,e[5]=a*h,e[9]=x-u*o,e[2]=-a*l,e[6]=o,e[10]=a*c}else if(t.order==="ZYX"){let u=a*h,m=a*p,g=o*h,x=o*p;e[0]=c*h,e[4]=g*l-m,e[8]=u*l+x,e[1]=c*p,e[5]=x*l+u,e[9]=m*l-g,e[2]=-l,e[6]=o*c,e[10]=a*c}else if(t.order==="YZX"){let u=a*c,m=a*l,g=o*c,x=o*l;e[0]=c*h,e[4]=x-u*p,e[8]=g*p+m,e[1]=p,e[5]=a*h,e[9]=-o*h,e[2]=-l*h,e[6]=m*p+g,e[10]=u-x*p}else if(t.order==="XZY"){let u=a*c,m=a*l,g=o*c,x=o*l;e[0]=c*h,e[4]=-p,e[8]=l*h,e[1]=u*p+x,e[5]=a*h,e[9]=m*p-g,e[2]=g*p-m,e[6]=o*h,e[10]=x*p+u}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(Gu,t,ku)}lookAt(t,e,n){let s=this.elements;return dn.subVectors(t,e),dn.lengthSq()===0&&(dn.z=1),dn.normalize(),pi.crossVectors(n,dn),pi.lengthSq()===0&&(Math.abs(n.z)===1?dn.x+=1e-4:dn.z+=1e-4,dn.normalize(),pi.crossVectors(n,dn)),pi.normalize(),Rr.crossVectors(dn,pi),s[0]=pi.x,s[4]=Rr.x,s[8]=dn.x,s[1]=pi.y,s[5]=Rr.y,s[9]=dn.y,s[2]=pi.z,s[6]=Rr.z,s[10]=dn.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,s=e.elements,r=this.elements,a=n[0],o=n[4],c=n[8],l=n[12],h=n[1],p=n[5],u=n[9],m=n[13],g=n[2],x=n[6],d=n[10],f=n[14],M=n[3],A=n[7],v=n[11],I=n[15],S=s[0],_=s[4],E=s[8],H=s[12],O=s[1],U=s[5],R=s[9],T=s[13],w=s[2],C=s[6],D=s[10],F=s[14],G=s[3],N=s[7],z=s[11],X=s[15];return r[0]=a*S+o*O+c*w+l*G,r[4]=a*_+o*U+c*C+l*N,r[8]=a*E+o*R+c*D+l*z,r[12]=a*H+o*T+c*F+l*X,r[1]=h*S+p*O+u*w+m*G,r[5]=h*_+p*U+u*C+m*N,r[9]=h*E+p*R+u*D+m*z,r[13]=h*H+p*T+u*F+m*X,r[2]=g*S+x*O+d*w+f*G,r[6]=g*_+x*U+d*C+f*N,r[10]=g*E+x*R+d*D+f*z,r[14]=g*H+x*T+d*F+f*X,r[3]=M*S+A*O+v*w+I*G,r[7]=M*_+A*U+v*C+I*N,r[11]=M*E+A*R+v*D+I*z,r[15]=M*H+A*T+v*F+I*X,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[4],s=t[8],r=t[12],a=t[1],o=t[5],c=t[9],l=t[13],h=t[2],p=t[6],u=t[10],m=t[14],g=t[3],x=t[7],d=t[11],f=t[15],M=c*m-l*u,A=o*m-l*p,v=o*u-c*p,I=a*m-l*h,S=a*u-c*h,_=a*p-o*h;return e*(x*M-d*A+f*v)-n*(g*M-d*I+f*S)+s*(g*A-x*I+f*_)-r*(g*v-x*S+d*_)}determinantAffine(){let t=this.elements,e=t[0],n=t[4],s=t[8],r=t[1],a=t[5],o=t[9],c=t[2],l=t[6],h=t[10];return e*(a*h-o*l)-n*(r*h-o*c)+s*(r*l-a*c)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,n){let s=this.elements;return t.isVector3?(s[12]=t.x,s[13]=t.y,s[14]=t.z):(s[12]=t,s[13]=e,s[14]=n),this}invert(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8],p=t[9],u=t[10],m=t[11],g=t[12],x=t[13],d=t[14],f=t[15],M=e*o-n*a,A=e*c-s*a,v=e*l-r*a,I=n*c-s*o,S=n*l-r*o,_=s*l-r*c,E=h*x-p*g,H=h*d-u*g,O=h*f-m*g,U=p*d-u*x,R=p*f-m*x,T=u*f-m*d,w=M*T-A*R+v*U+I*O-S*H+_*E;if(w===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let C=1/w;return t[0]=(o*T-c*R+l*U)*C,t[1]=(s*R-n*T-r*U)*C,t[2]=(x*_-d*S+f*I)*C,t[3]=(u*S-p*_-m*I)*C,t[4]=(c*O-a*T-l*H)*C,t[5]=(e*T-s*O+r*H)*C,t[6]=(d*v-g*_-f*A)*C,t[7]=(h*_-u*v+m*A)*C,t[8]=(a*R-o*O+l*E)*C,t[9]=(n*O-e*R-r*E)*C,t[10]=(g*S-x*v+f*M)*C,t[11]=(p*v-h*S-m*M)*C,t[12]=(o*H-a*U-c*E)*C,t[13]=(e*U-n*H+s*E)*C,t[14]=(x*A-g*I-d*M)*C,t[15]=(h*I-p*A+u*M)*C,this}scale(t){let e=this.elements,n=t.x,s=t.y,r=t.z;return e[0]*=n,e[4]*=s,e[8]*=r,e[1]*=n,e[5]*=s,e[9]*=r,e[2]*=n,e[6]*=s,e[10]*=r,e[3]*=n,e[7]*=s,e[11]*=r,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],n=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],s=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,n,s))}makeTranslation(t,e,n){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,n,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),n=Math.sin(t);return this.set(1,0,0,0,0,e,-n,0,0,n,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,0,n,0,0,1,0,0,-n,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,0,n,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let n=Math.cos(e),s=Math.sin(e),r=1-n,a=t.x,o=t.y,c=t.z,l=r*a,h=r*o;return this.set(l*a+n,l*o-s*c,l*c+s*o,0,l*o+s*c,h*o+n,h*c-s*a,0,l*c-s*o,h*c+s*a,r*c*c+n,0,0,0,0,1),this}makeScale(t,e,n){return this.set(t,0,0,0,0,e,0,0,0,0,n,0,0,0,0,1),this}makeShear(t,e,n,s,r,a){return this.set(1,n,r,0,t,1,a,0,e,s,1,0,0,0,0,1),this}compose(t,e,n){let s=this.elements,r=e._x,a=e._y,o=e._z,c=e._w,l=r+r,h=a+a,p=o+o,u=r*l,m=r*h,g=r*p,x=a*h,d=a*p,f=o*p,M=c*l,A=c*h,v=c*p,I=n.x,S=n.y,_=n.z;return s[0]=(1-(x+f))*I,s[1]=(m+v)*I,s[2]=(g-A)*I,s[3]=0,s[4]=(m-v)*S,s[5]=(1-(u+f))*S,s[6]=(d+M)*S,s[7]=0,s[8]=(g+A)*_,s[9]=(d-M)*_,s[10]=(1-(u+x))*_,s[11]=0,s[12]=t.x,s[13]=t.y,s[14]=t.z,s[15]=1,this}decompose(t,e,n){let s=this.elements;t.x=s[12],t.y=s[13],t.z=s[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),e.identity(),this;let a=Ki.set(s[0],s[1],s[2]).length(),o=Ki.set(s[4],s[5],s[6]).length(),c=Ki.set(s[8],s[9],s[10]).length();r<0&&(a=-a),Pn.copy(this);let l=1/a,h=1/o,p=1/c;return Pn.elements[0]*=l,Pn.elements[1]*=l,Pn.elements[2]*=l,Pn.elements[4]*=h,Pn.elements[5]*=h,Pn.elements[6]*=h,Pn.elements[8]*=p,Pn.elements[9]*=p,Pn.elements[10]*=p,e.setFromRotationMatrix(Pn),n.x=a,n.y=o,n.z=c,this}makePerspective(t,e,n,s,r,a,o=Sn,c=!1){let l=this.elements,h=2*r/(e-t),p=2*r/(n-s),u=(e+t)/(e-t),m=(n+s)/(n-s),g,x;if(c)g=r/(a-r),x=a*r/(a-r);else if(o===Sn)g=-(a+r)/(a-r),x=-2*a*r/(a-r);else if(o===us)g=-a/(a-r),x=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return l[0]=h,l[4]=0,l[8]=u,l[12]=0,l[1]=0,l[5]=p,l[9]=m,l[13]=0,l[2]=0,l[6]=0,l[10]=g,l[14]=x,l[3]=0,l[7]=0,l[11]=-1,l[15]=0,this}makeOrthographic(t,e,n,s,r,a,o=Sn,c=!1){let l=this.elements,h=2/(e-t),p=2/(n-s),u=-(e+t)/(e-t),m=-(n+s)/(n-s),g,x;if(c)g=1/(a-r),x=a/(a-r);else if(o===Sn)g=-2/(a-r),x=-(a+r)/(a-r);else if(o===us)g=-1/(a-r),x=-r/(a-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return l[0]=h,l[4]=0,l[8]=0,l[12]=u,l[1]=0,l[5]=p,l[9]=0,l[13]=m,l[2]=0,l[6]=0,l[10]=g,l[14]=x,l[3]=0,l[7]=0,l[11]=0,l[15]=1,this}equals(t){let e=this.elements,n=t.elements;for(let s=0;s<16;s++)if(e[s]!==n[s])return!1;return!0}fromArray(t,e=0){for(let n=0;n<16;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t[e+9]=n[9],t[e+10]=n[10],t[e+11]=n[11],t[e+12]=n[12],t[e+13]=n[13],t[e+14]=n[14],t[e+15]=n[15],t}},Ki=new J,Pn=new Ce,Gu=new J(0,0,0),ku=new J(1,1,1),pi=new J,Rr=new J,dn=new J,Al=new Ce,El=new Be,cn=class i{constructor(t=0,e=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=n,this._order=s}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,n,s=this._order){return this._x=t,this._y=e,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,n=!0){let s=t.elements,r=s[0],a=s[4],o=s[8],c=s[1],l=s[5],h=s[9],p=s[2],u=s[6],m=s[10];switch(e){case"XYZ":this._y=Math.asin(pe(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-h,m),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(u,l),this._z=0);break;case"YXZ":this._x=Math.asin(-pe(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(o,m),this._z=Math.atan2(c,l)):(this._y=Math.atan2(-p,r),this._z=0);break;case"ZXY":this._x=Math.asin(pe(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(-p,m),this._z=Math.atan2(-a,l)):(this._y=0,this._z=Math.atan2(c,r));break;case"ZYX":this._y=Math.asin(-pe(p,-1,1)),Math.abs(p)<.9999999?(this._x=Math.atan2(u,m),this._z=Math.atan2(c,r)):(this._x=0,this._z=Math.atan2(-a,l));break;case"YZX":this._z=Math.asin(pe(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-h,l),this._y=Math.atan2(-p,r)):(this._x=0,this._y=Math.atan2(o,m));break;case"XZY":this._z=Math.asin(-pe(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(u,l),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-h,m),this._y=0);break;default:Qt("Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,n===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,n){return Al.makeRotationFromQuaternion(t),this.setFromRotationMatrix(Al,e,n)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return El.setFromEuler(this),this.setFromQuaternion(El,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};cn.DEFAULT_ORDER="XYZ";var ks=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},Vu=0,Cl=new J,Qi=new Be,ti=new Ce,Ir=new J,Ds=new J,Hu=new J,Wu=new Be,Rl=new J(1,0,0),Il=new J(0,1,0),Pl=new J(0,0,1),Ll={type:"added"},qu={type:"removed"},ji={type:"childadded",child:null},Vo={type:"childremoved",child:null},Ho=!0,Wo=!0,ln=class i extends Yn{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Vu++}),this.uuid=hr(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let t=new J,e=new cn,n=new Be,s=new J(1,1,1);function r(){n.setFromEuler(e,!1)}function a(){e.setFromQuaternion(n,void 0,!1)}e._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new Ce},normalMatrix:{value:new te}}),this.matrix=new Ce,this.matrixWorld=new Ce,this.matrixAutoUpdate=Ho,this.matrixWorldAutoUpdate=Wo,this.matrixWorldNeedsUpdate=!1,this.layers=new ks,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return Qi.setFromAxisAngle(t,e),this.quaternion.multiply(Qi),this}rotateOnWorldAxis(t,e){return Qi.setFromAxisAngle(t,e),this.quaternion.premultiply(Qi),this}rotateX(t){return this.rotateOnAxis(Rl,t)}rotateY(t){return this.rotateOnAxis(Il,t)}rotateZ(t){return this.rotateOnAxis(Pl,t)}translateOnAxis(t,e){return Cl.copy(t).applyQuaternion(this.quaternion),this.position.add(Cl.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(Rl,t)}translateY(t){return this.translateOnAxis(Il,t)}translateZ(t){return this.translateOnAxis(Pl,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(ti.copy(this.matrixWorld).invert())}lookAt(t,e,n){t.isVector3?Ir.copy(t):Ir.set(t,e,n);let s=this.parent;this.updateWorldMatrix(!0,!1),Ds.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?ti.lookAt(Ds,Ir,this.up):ti.lookAt(Ir,Ds,this.up),this.quaternion.setFromRotationMatrix(ti),s&&(ti.extractRotation(s.matrixWorld),Qi.setFromRotationMatrix(ti),this.quaternion.premultiply(Qi.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(Jt("Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.removeFromParent(),t.parent=this,this.children.push(t),t.dispatchEvent(Ll),ji.child=t,this.dispatchEvent(ji),ji.child=null):Jt("Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(qu),Vo.child=t,this.dispatchEvent(Vo),Vo.child=null),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),ti.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),ti.multiply(t.parent.matrixWorld)),t.applyMatrix4(ti),t.removeFromParent(),t.parent=this,this.children.push(t),t.updateWorldMatrix(!1,!0),t.dispatchEvent(Ll),ji.child=t,this.dispatchEvent(ji),ji.child=null,this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let n=0,s=this.children.length;n<s;n++){let a=this.children[n].getObjectByProperty(t,e);if(a!==void 0)return a}}getObjectsByProperty(t,e,n=[]){this[t]===e&&n.push(this);let s=this.children;for(let r=0,a=s.length;r<a;r++)s[r].getObjectsByProperty(t,e,n);return n}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ds,t,Hu),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ds,Wu,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(t){t(this);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let t=this.pivot;if(t!==null){let e=t.x,n=t.y,s=t.z,r=this.matrix.elements;r[12]+=e-r[0]*e-r[4]*n-r[8]*s,r[13]+=n-r[1]*e-r[5]*n-r[9]*s,r[14]+=s-r[2]*e-r[6]*n-r[10]*s}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].updateMatrixWorld(t)}updateWorldMatrix(t,e,n=!1){let s=this.parent;if(t===!0&&s!==null&&s.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),e===!0){let r=this.children;for(let a=0,o=r.length;a<o;a++)r[a].updateWorldMatrix(!1,!0,n)}return n}toJSON(t){let e=t===void 0||typeof t=="string",n={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,s.name=this.name,s.castShadow=this.castShadow,s.receiveShadow=this.receiveShadow,s.visible=this.visible,s.frustumCulled=this.frustumCulled,s.renderOrder=this.renderOrder,s.static=this.static,s.matrixAutoUpdate=this.matrixAutoUpdate,s.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.pivot!==null&&(s.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(s.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(s.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(s.count=this.count),this.isInstancedMesh&&(s.type="InstancedMesh",s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(s.morphTexture=this.morphTexture.toJSON(t))),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),s.instanceInfo=this._instanceInfo.map(o=>({...o})),s.availableInstanceIds=this._availableInstanceIds.slice(),s.availableGeometryIds=this._availableGeometryIds.slice(),s.nextIndexStart=this._nextIndexStart,s.nextVertexStart=this._nextVertexStart,s.geometryCount=this._geometryCount,s.maxInstanceCount=this._maxInstanceCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.matricesTexture=this._matricesTexture.toJSON(t),s.indirectTexture=this._indirectTexture.toJSON(t),this._colorsTexture!==null&&(s.colorsTexture=this._colorsTexture.toJSON(t)),this.boundingSphere!==null&&(s.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(s.boundingBox=this.boundingBox.toJSON()));function r(o,c){return o[c.uuid]===void 0&&(o[c.uuid]=c.toJSON(t)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(t.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let c=o.shapes;if(Array.isArray(c))for(let l=0,h=c.length;l<h;l++){let p=c[l];r(t.shapes,p)}else r(t.shapes,c)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(t.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let c=0,l=this.material.length;c<l;c++)o.push(r(t.materials,this.material[c]));s.material=o}else s.material=r(t.materials,this.material);if(this.children.length>0){s.children=[];for(let o=0;o<this.children.length;o++)s.children.push(this.children[o].toJSON(t).object)}if(this.animations.length>0){s.animations=[];for(let o=0;o<this.animations.length;o++){let c=this.animations[o];s.animations.push(r(t.animations,c))}}if(e){let o=a(t.geometries),c=a(t.materials),l=a(t.textures),h=a(t.images),p=a(t.shapes),u=a(t.skeletons),m=a(t.animations),g=a(t.nodes);o.length>0&&(n.geometries=o),c.length>0&&(n.materials=c),l.length>0&&(n.textures=l),h.length>0&&(n.images=h),p.length>0&&(n.shapes=p),u.length>0&&(n.skeletons=u),m.length>0&&(n.animations=m),g.length>0&&(n.nodes=g)}return n.object=s,n;function a(o){let c=[];for(let l in o){let h=o[l];delete h.metadata,c.push(h)}return c}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.pivot=t.pivot!==null?t.pivot.clone():null,this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.static=t.static,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let n=0;n<t.children.length;n++){let s=t.children[n];this.add(s.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return Tn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Ho}static set DEFAULT_MATRIX_AUTO_UPDATE(t){Tn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Ho=t}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return Tn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Wo}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(t){Tn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Wo=t}};ln.DEFAULT_UP=new J(0,1,0);var re=class extends ln{constructor(){super(),this.isGroup=!0,this.type="Group"}},Xu={type:"move"},ps=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new re,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new re,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new J,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new J),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new re,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new J,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new J,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let n of t.hand.values())this._getHandJoint(e,n)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,n){let s=null,r=null,a=null,o=this._targetRay,c=this._grip,l=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(l&&t.hand){a=!0;for(let x of t.hand.values()){let d=e.getJointPose(x,n),f=this._getHandJoint(l,x);d!==null&&(f.matrix.fromArray(d.transform.matrix),f.matrix.decompose(f.position,f.quaternion,f.scale),f.matrixWorldNeedsUpdate=!0,f.jointRadius=d.radius),f.visible=d!==null}let h=l.joints["index-finger-tip"],p=l.joints["thumb-tip"],u=h.position.distanceTo(p.position),m=.02,g=.005;l.inputState.pinching&&u>m+g?(l.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!l.inputState.pinching&&u<=m-g&&(l.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else c!==null&&t.gripSpace&&(r=e.getPose(t.gripSpace,n),r!==null&&(c.matrix.fromArray(r.transform.matrix),c.matrix.decompose(c.position,c.quaternion,c.scale),c.matrixWorldNeedsUpdate=!0,r.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(r.linearVelocity)):c.hasLinearVelocity=!1,r.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(r.angularVelocity)):c.hasAngularVelocity=!1,c.eventsEnabled&&c.dispatchEvent({type:"gripUpdated",data:t,target:this})));o!==null&&(s=e.getPose(t.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(Xu)))}return o!==null&&(o.visible=s!==null),c!==null&&(c.visible=r!==null),l!==null&&(l.visible=a!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let n=new re;n.matrixAutoUpdate=!1,n.visible=!1,t.joints[e.jointName]=n,t.add(n)}return t.joints[e.jointName]}},Ph={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Ln={h:0,s:0,l:0},Di={h:0,s:0,l:0};function qo(i,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?i+(t-i)*6*e:e<1/2?t:e<2/3?i+(t-i)*6*(2/3-e):i}var ne=class{constructor(t,e,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,n)}set(t,e,n){if(e===void 0&&n===void 0){let s=t;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(t,e,n);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=mn){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,xe.colorSpaceToWorking(this,e),this}setRGB(t,e,n,s=xe.workingColorSpace){return this.r=t,this.g=e,this.b=n,xe.colorSpaceToWorking(this,s),this}setHSL(t,e,n,s=xe.workingColorSpace){if(t=Nu(t,1),e=pe(e,0,1),n=pe(n,0,1),e===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+e):n+e-n*e,a=2*n-r;this.r=qo(a,r,t+1/3),this.g=qo(a,r,t),this.b=qo(a,r,t-1/3)}return xe.colorSpaceToWorking(this,s),this}setStyle(t,e=mn){function n(r){r!==void 0&&parseFloat(r)<1&&Qt("Color: Alpha component of "+t+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(t)){let r,a=s[1],o=s[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,e);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,e);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,e);break;default:Qt("Color: Unknown color model "+t)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(t)){let r=s[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,e);if(a===6)return this.setHex(parseInt(r,16),e);Qt("Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=mn){let n=Ph[t.toLowerCase()];return n!==void 0?this.setHex(n,e):Qt("Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=ri(t.r),this.g=ri(t.g),this.b=ri(t.b),this}copyLinearToSRGB(t){return this.r=ls(t.r),this.g=ls(t.g),this.b=ls(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=mn){return xe.workingToColorSpace(je.copy(this),t),Math.round(pe(je.r*255,0,255))*65536+Math.round(pe(je.g*255,0,255))*256+Math.round(pe(je.b*255,0,255))}getHexString(t=mn){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=xe.workingColorSpace){xe.workingToColorSpace(je.copy(this),e);let n=je.r,s=je.g,r=je.b,a=Math.max(n,s,r),o=Math.min(n,s,r),c,l,h=(o+a)/2;if(o===a)c=0,l=0;else{let p=a-o;switch(l=h<=.5?p/(a+o):p/(2-a-o),a){case n:c=(s-r)/p+(s<r?6:0);break;case s:c=(r-n)/p+2;break;case r:c=(n-s)/p+4;break}c/=6}return t.h=c,t.s=l,t.l=h,t}getRGB(t,e=xe.workingColorSpace){return xe.workingToColorSpace(je.copy(this),e),t.r=je.r,t.g=je.g,t.b=je.b,t}getStyle(t=mn){xe.workingToColorSpace(je.copy(this),t);let e=je.r,n=je.g,s=je.b;return t!==mn?`color(${t} ${e.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(t,e,n){return this.getHSL(Ln),this.setHSL(Ln.h+t,Ln.s+e,Ln.l+n)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,n){return this.r=t.r+(e.r-t.r)*n,this.g=t.g+(e.g-t.g)*n,this.b=t.b+(e.b-t.b)*n,this}lerpHSL(t,e){this.getHSL(Ln),t.getHSL(Di),Ln.s===0&&(Ln.h=Di.h),Di.s===0&&(Di.h=Ln.h);let n=Oo(Ln.h,Di.h,e),s=Oo(Ln.s,Di.s,e),r=Oo(Ln.l,Di.l,e);return this.setHSL(n,s,r),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,n=this.g,s=this.b,r=t.elements;return this.r=r[0]*e+r[3]*n+r[6]*s,this.g=r[1]*e+r[4]*n+r[7]*s,this.b=r[2]*e+r[5]*n+r[8]*s,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},je=new ne;ne.NAMES=Ph;var Vs=class extends ln{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new cn,this.environmentIntensity=1,this.environmentRotation=new cn,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),this.background=t.background!==null?t.background.clone():null,this.environment=t.environment!==null?t.environment.clone():null,this.fog=t.fog!==null?t.fog.clone():null,this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,this.backgroundRotation.copy(t.backgroundRotation),this.environmentIntensity=t.environmentIntensity,this.environmentRotation.copy(t.environmentRotation),this.overrideMaterial=t.overrideMaterial!==null?t.overrideMaterial.clone():null,this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),e.object.backgroundBlurriness=this.backgroundBlurriness,e.object.backgroundIntensity=this.backgroundIntensity,e.object.backgroundRotation=this.backgroundRotation.toArray(),e.object.environmentIntensity=this.environmentIntensity,e.object.environmentRotation=this.environmentRotation.toArray(),e}},Dn=new J,ei=new J,Xo=new J,ni=new J,ts=new J,es=new J,Dl=new J,Yo=new J,Zo=new J,Jo=new J,$o=new Re,Ko=new Re,Qo=new Re,Hs=class i{constructor(t=new J,e=new J,n=new J){this.a=t,this.b=e,this.c=n}static getNormal(t,e,n,s){s.subVectors(n,e),Dn.subVectors(t,e),s.cross(Dn);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(t,e,n,s,r){Dn.subVectors(s,e),ei.subVectors(n,e),Xo.subVectors(t,e);let a=Dn.dot(Dn),o=Dn.dot(ei),c=Dn.dot(Xo),l=ei.dot(ei),h=ei.dot(Xo),p=a*l-o*o;if(p===0)return r.set(0,0,0),null;let u=1/p,m=(l*c-o*h)*u,g=(a*h-o*c)*u;return r.set(1-m-g,g,m)}static containsPoint(t,e,n,s){return this.getBarycoord(t,e,n,s,ni)===null?!1:ni.x>=0&&ni.y>=0&&ni.x+ni.y<=1}static getInterpolation(t,e,n,s,r,a,o,c){return this.getBarycoord(t,e,n,s,ni)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(r,ni.x),c.addScaledVector(a,ni.y),c.addScaledVector(o,ni.z),c)}static getInterpolatedAttribute(t,e,n,s,r,a){return $o.setScalar(0),Ko.setScalar(0),Qo.setScalar(0),$o.fromBufferAttribute(t,e),Ko.fromBufferAttribute(t,n),Qo.fromBufferAttribute(t,s),a.setScalar(0),a.addScaledVector($o,r.x),a.addScaledVector(Ko,r.y),a.addScaledVector(Qo,r.z),a}static isFrontFacing(t,e,n,s){return Dn.subVectors(n,e),ei.subVectors(t,e),Dn.cross(ei).dot(s)<0}set(t,e,n){return this.a.copy(t),this.b.copy(e),this.c.copy(n),this}setFromPointsAndIndices(t,e,n,s){return this.a.copy(t[e]),this.b.copy(t[n]),this.c.copy(t[s]),this}setFromAttributeAndIndices(t,e,n,s){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,n),this.c.fromBufferAttribute(t,s),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return Dn.subVectors(this.c,this.b),ei.subVectors(this.a,this.b),Dn.cross(ei).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return i.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return i.getBarycoord(t,this.a,this.b,this.c,e)}getInterpolation(t,e,n,s,r){return i.getInterpolation(t,this.a,this.b,this.c,e,n,s,r)}containsPoint(t){return i.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return i.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let n=this.a,s=this.b,r=this.c,a,o;ts.subVectors(s,n),es.subVectors(r,n),Yo.subVectors(t,n);let c=ts.dot(Yo),l=es.dot(Yo);if(c<=0&&l<=0)return e.copy(n);Zo.subVectors(t,s);let h=ts.dot(Zo),p=es.dot(Zo);if(h>=0&&p<=h)return e.copy(s);let u=c*p-h*l;if(u<=0&&c>=0&&h<=0&&c-h>0)return a=c/(c-h),e.copy(n).addScaledVector(ts,a);Jo.subVectors(t,r);let m=ts.dot(Jo),g=es.dot(Jo);if(g>=0&&m<=g)return e.copy(r);let x=m*l-c*g;if(x<=0&&l>=0&&g<=0)return o=l/(l-g),e.copy(n).addScaledVector(es,o);let d=h*g-m*p;if(d<=0&&p-h>=0&&m-g>=0)return Dl.subVectors(r,s),o=(p-h)/(p-h+(m-g)),e.copy(s).addScaledVector(Dl,o);let f=1/(d+x+u);return a=x*f,o=u*f,e.copy(n).addScaledVector(ts,a).addScaledVector(es,o)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},vi=class{constructor(t=new J(1/0,1/0,1/0),e=new J(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e+=3)this.expandByPoint(Nn.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,n=t.count;e<n;e++)this.expandByPoint(Nn.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let n=Nn.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(n),this.max.copy(t).add(n),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let n=t.geometry;if(n!==void 0){let r=n.getAttribute("position");if(e===!0&&r!==void 0&&t.isInstancedMesh!==!0&&t.isBatchedMesh!==!0)for(let a=0,o=r.count;a<o;a++)t.isMesh===!0?t.getVertexPosition(a,Nn):Nn.fromBufferAttribute(r,a),Nn.applyMatrix4(t.matrixWorld),this.expandByPoint(Nn);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),Pr.copy(t.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Pr.copy(n.boundingBox)),Pr.applyMatrix4(t.matrixWorld),this.union(Pr)}let s=t.children;for(let r=0,a=s.length;r<a;r++)this.expandByObject(s[r],e);return this}containsPoint(t){return t.x>=this.min.x&&t.x<=this.max.x&&t.y>=this.min.y&&t.y<=this.max.y&&t.z>=this.min.z&&t.z<=this.max.z}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return t.max.x>=this.min.x&&t.min.x<=this.max.x&&t.max.y>=this.min.y&&t.min.y<=this.max.y&&t.max.z>=this.min.z&&t.min.z<=this.max.z}intersectsSphere(t){return t.isEmpty()?!1:(this.clampPoint(t.center,Nn),Nn.distanceToSquared(t.center)<=t.radius*t.radius)}intersectsPlane(t){let e,n;return t.normal.x>0?(e=t.normal.x*this.min.x,n=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,n=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,n+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,n+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,n+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,n+=t.normal.z*this.min.z),e<=-t.constant&&n>=-t.constant}intersectsTriangle(t){if(this.isEmpty()||(this.getCenter(Ns),Lr.subVectors(this.max,Ns),ns.subVectors(t.a,Ns),is.subVectors(t.b,Ns),ss.subVectors(t.c,Ns),!jo(Yu,ns,is,ss,Lr)))return!1;mi.subVectors(is,ns),gi.subVectors(ss,is),Ni.subVectors(ns,ss);let e=[0,-mi.z,mi.y,0,-gi.z,gi.y,0,-Ni.z,Ni.y,mi.z,0,-mi.x,gi.z,0,-gi.x,Ni.z,0,-Ni.x,-mi.y,mi.x,0,-gi.y,gi.x,0,-Ni.y,Ni.x,0];return jo(e,ns,is,ss,Lr)?(Dr.crossVectors(mi,gi),e=[Dr.x,Dr.y,Dr.z],jo(e,ns,is,ss,Lr)):!1}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,Nn).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(Nn).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(ii[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),ii[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),ii[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),ii[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),ii[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),ii[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),ii[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),ii[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(ii),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(t){return this.min.fromArray(t.min),this.max.fromArray(t.max),this}},ii=[new J,new J,new J,new J,new J,new J,new J,new J],Nn=new J,Pr=new vi,ns=new J,is=new J,ss=new J,mi=new J,gi=new J,Ni=new J,Ns=new J,Lr=new J,Dr=new J,Ui=new J,Yu=[1,0,0,0,1,0,0,0,1];function jo(i,t,e,n,s){for(let r=0,a=i.length-3;r<=a;r+=3){Ui.fromArray(i,r);let o=s.x*Math.abs(Ui.x)+s.y*Math.abs(Ui.y)+s.z*Math.abs(Ui.z),c=t.dot(Ui),l=e.dot(Ui),h=n.dot(Ui);if(Math.max(-Math.max(c,l,h),Math.min(c,l,h))>o)return!1}return!0}var Ge=new J,Nr=new he,Zu=0,Ye=class extends Yn{constructor(t,e,n=!1){if(super(),Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:Zu++}),this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=n,this.usage=Ah,this.updateRanges=[],this.gpuType=An,this.version=0,this._normalizationScale=t!==void 0?Gc(t):void 0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this._normalizationScale=t._normalizationScale,this}copyAt(t,e,n){t*=this.itemSize,n*=e.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[t+s]=e.array[n+s];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,n=this.count;e<n;e++)Nr.fromBufferAttribute(this,e),Nr.applyMatrix3(t),this.setXY(e,Nr.x,Nr.y);else if(this.itemSize===3)for(let e=0,n=this.count;e<n;e++)Ge.fromBufferAttribute(this,e),Ge.applyMatrix3(t),this.setXYZ(e,Ge.x,Ge.y,Ge.z);return this}applyMatrix4(t){for(let e=0,n=this.count;e<n;e++)Ge.fromBufferAttribute(this,e),Ge.applyMatrix4(t),this.setXYZ(e,Ge.x,Ge.y,Ge.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)Ge.fromBufferAttribute(this,e),Ge.applyNormalMatrix(t),this.setXYZ(e,Ge.x,Ge.y,Ge.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)Ge.fromBufferAttribute(this,e),Ge.transformDirection(t),this.setXYZ(e,Ge.x,Ge.y,Ge.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let n=this.array[t*this.itemSize+e];return this.normalized&&(n=this._denormalize(n)),n}setComponent(t,e,n){return this.normalized&&(n=this._normalize(n)),this.array[t*this.itemSize+e]=n,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=this._denormalize(e)),e}setX(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=this._denormalize(e)),e}setY(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=this._denormalize(e)),e}setZ(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=this._denormalize(e)),e}setW(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,n){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n)),this.array[t+0]=e,this.array[t+1]=n,this}setXYZ(t,e,n,s){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n),s=this._normalize(s)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=s,this}setXYZW(t,e,n,s,r){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n),s=this._normalize(s),r=this._normalize(r)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=s,this.array[t+3]=r,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return t.name=this.name,t.usage=this.usage,t.gpuType=this.gpuType,t}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(t){let e=this._normalizationScale;return e!==void 0?Math.max(t/e,-1):Uu(t,this.array)}_normalize(t){let e=this._normalizationScale;return e!==void 0?Math.round(t*e):Fu(t,this.array)}};var Ws=class extends Ye{constructor(t,e,n){super(new Uint16Array(t),e,n)}};var qs=class extends Ye{constructor(t,e,n){super(new Uint32Array(t),e,n)}};var Ze=class extends Ye{constructor(t,e,n){super(new Float32Array(t),e,n)}},Ju=new vi,Us=new J,tc=new J,ms=class{constructor(t=new J,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let n=this.center;e!==void 0?n.copy(e):Ju.setFromPoints(t).getCenter(n);let s=0;for(let r=0,a=t.length;r<a;r++)s=Math.max(s,n.distanceToSquared(t[r]));return this.radius=Math.sqrt(s),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return this.radius>=0&&t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){if(this.isEmpty()||t.isEmpty())return!1;let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let n=this.center.distanceToSquared(t);return e.copy(t),n>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;Us.subVectors(t,this.center);let e=Us.lengthSq();if(e>this.radius*this.radius){let n=Math.sqrt(e),s=(n-this.radius)*.5;this.center.addScaledVector(Us,s/n),this.radius+=s}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(tc.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(Us.copy(t.center).add(tc)),this.expandByPoint(Us.copy(t.center).sub(tc))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(t){return this.radius=t.radius,this.center.fromArray(t.center),this}},$u=0,yn=new Ce,ec=new ln,rs=new J,pn=new vi,Fs=new vi,Wn=new J,Ur=new J,Fr=new J,wn=class i extends Yn{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:$u++}),this.uuid=hr(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(Pu(t)?qs:Ws)(t,1):this.index=t,this}setIndirect(t,e=0){return this.indirect=t,this.indirectOffset=e,this}getIndirect(){return this.indirect}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,n=0){this.groups.push({start:t,count:e,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new te().getNormalMatrix(t);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(t),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(t){return yn.makeRotationFromQuaternion(t),this.applyMatrix4(yn),this}rotateX(t){return yn.makeRotationX(t),this.applyMatrix4(yn),this}rotateY(t){return yn.makeRotationY(t),this.applyMatrix4(yn),this}rotateZ(t){return yn.makeRotationZ(t),this.applyMatrix4(yn),this}translate(t,e,n){return yn.makeTranslation(t,e,n),this.applyMatrix4(yn),this}scale(t,e,n){return yn.makeScale(t,e,n),this.applyMatrix4(yn),this}lookAt(t){return ec.lookAt(t),ec.updateMatrix(),this.applyMatrix4(ec.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(rs).negate(),this.translate(rs.x,rs.y,rs.z),this}setFromPoints(t){let e=this.getAttribute("position");if(e===void 0){let n=[];for(let s=0,r=t.length;s<r;s++){let a=t[s];n.push(a.x,a.y,a.z||0)}this.setAttribute("position",new Ze(n,3))}else{let n=Math.min(t.length,e.count);for(let s=0;s<n;s++){let r=t[s];e.setXYZ(s,r.x,r.y,r.z||0)}t.length>e.count&&Qt("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),e.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new vi);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){Jt("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new J(-1/0,-1/0,-1/0),new J(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let n=0,s=e.length;n<s;n++){let r=e[n];pn.setFromBufferAttribute(r),this.morphTargetsRelative?(Ur.addVectors(this.boundingBox.min,pn.min),Fr.addVectors(this.boundingBox.max,pn.max),this.boundingBox.expandByPoint(Ur),this.boundingBox.expandByPoint(Fr)):(this.boundingBox.expandByPoint(pn.min),this.boundingBox.expandByPoint(pn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&Jt('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new ms);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){Jt("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new J,1/0);return}if(t){let n=this.boundingSphere.center;if(pn.setFromBufferAttribute(t),e)for(let r=0,a=e.length;r<a;r++){let o=e[r];Fs.setFromBufferAttribute(o),this.morphTargetsRelative?(Ur.addVectors(pn.min,Fs.min),Fr.addVectors(pn.max,Fs.max),pn.expandByPoint(Ur),pn.expandByPoint(Fr)):(pn.expandByPoint(Fs.min),pn.expandByPoint(Fs.max))}pn.getCenter(n);let s=0;for(let r=0,a=t.count;r<a;r++)Wn.fromBufferAttribute(t,r),s=Math.max(s,n.distanceToSquared(Wn));if(e)for(let r=0,a=e.length;r<a;r++){let o=e[r],c=this.morphTargetsRelative;for(let l=0,h=o.count;l<h;l++)Wn.fromBufferAttribute(o,l),c&&(rs.fromBufferAttribute(t,l),Wn.add(rs)),s=Math.max(s,n.distanceToSquared(Wn))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&Jt('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){Jt("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=e.position,s=e.normal,r=e.uv,a=this.getAttribute("tangent");(a===void 0||a.count!==n.count)&&(a=new Ye(new Float32Array(4*n.count),4),this.setAttribute("tangent",a));let o=[],c=[],l=new Uint8Array(n.count);for(let H=0;H<n.count;H++)o[H]=new J,c[H]=new J;let h=new J,p=new J,u=new J,m=new he,g=new he,x=new he,d=new J,f=new J;function M(H,O,U){l[H]=l[O]=l[U]=1,h.fromBufferAttribute(n,H),p.fromBufferAttribute(n,O),u.fromBufferAttribute(n,U),m.fromBufferAttribute(r,H),g.fromBufferAttribute(r,O),x.fromBufferAttribute(r,U),p.sub(h),u.sub(h),g.sub(m),x.sub(m);let R=1/(g.x*x.y-x.x*g.y);isFinite(R)&&(d.copy(p).multiplyScalar(x.y).addScaledVector(u,-g.y).multiplyScalar(R),f.copy(u).multiplyScalar(g.x).addScaledVector(p,-x.x).multiplyScalar(R),o[H].add(d),o[O].add(d),o[U].add(d),c[H].add(f),c[O].add(f),c[U].add(f))}let A=this.groups;A.length===0&&(A=[{start:0,count:t.count}]);for(let H=0,O=A.length;H<O;++H){let U=A[H],R=U.start,T=U.count;for(let w=R,C=Math.min(t.count,R+T);w<C;w+=3)M(t.getX(w+0),t.getX(w+1),t.getX(w+2))}let v=new J,I=new J,S=new J,_=new J;function E(H){S.fromBufferAttribute(s,H),_.copy(S);let O=o[H];v.copy(O),v.sub(S.multiplyScalar(S.dot(O))).normalize(),v.lengthSq()===0&&(Math.abs(_.x)<.9?v.set(1,0,0):v.set(0,1,0),v.crossVectors(_,v).normalize()),I.crossVectors(_,O);let R=I.dot(c[H])<0?-1:1;a.setXYZW(H,v.x,v.y,v.z,R)}for(let H=0,O=n.count;H<O;++H)l[H]&&E(H);this._transformed=!0}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==e.count)n=new Ye(new Float32Array(e.count*3),3),this.setAttribute("normal",n);else for(let u=0,m=n.count;u<m;u++)n.setXYZ(u,0,0,0);let s=new J,r=new J,a=new J,o=new J,c=new J,l=new J,h=new J,p=new J;if(t)for(let u=0,m=t.count;u<m;u+=3){let g=t.getX(u+0),x=t.getX(u+1),d=t.getX(u+2);s.fromBufferAttribute(e,g),r.fromBufferAttribute(e,x),a.fromBufferAttribute(e,d),h.subVectors(a,r),p.subVectors(s,r),h.cross(p),o.fromBufferAttribute(n,g),c.fromBufferAttribute(n,x),l.fromBufferAttribute(n,d),o.add(h),c.add(h),l.add(h),n.setXYZ(g,o.x,o.y,o.z),n.setXYZ(x,c.x,c.y,c.z),n.setXYZ(d,l.x,l.y,l.z)}else for(let u=0,m=e.count;u<m;u+=3)s.fromBufferAttribute(e,u+0),r.fromBufferAttribute(e,u+1),a.fromBufferAttribute(e,u+2),h.subVectors(a,r),p.subVectors(s,r),h.cross(p),n.setXYZ(u+0,h.x,h.y,h.z),n.setXYZ(u+1,h.x,h.y,h.z),n.setXYZ(u+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,n=t.count;e<n;e++)Wn.fromBufferAttribute(t,e),Wn.normalize(),t.setXYZ(e,Wn.x,Wn.y,Wn.z)}toNonIndexed(){function t(o,c){let l=o.array,h=o.itemSize,p=o.normalized,u=new l.constructor(c.length*h),m=0,g=0;for(let x=0,d=c.length;x<d;x++){o.isInterleavedBufferAttribute?m=c[x]*o.data.stride+o.offset:m=c[x]*h;for(let f=0;f<h;f++)u[g++]=l[m++]}return new Ye(u,h,p)}if(this.index===null)return Qt("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new i,n=this.index.array,s=this.attributes;for(let o in s){let c=s[o],l=t(c,n);e.setAttribute(o,l)}let r=this.morphAttributes;for(let o in r){let c=[],l=r[o];for(let h=0,p=l.length;h<p;h++){let u=l[h],m=t(u,n);c.push(m)}e.morphAttributes[o]=c}e.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,c=a.length;o<c;o++){let l=a[o];e.addGroup(l.start,l.count,l.materialIndex)}return e}toJSON(){let t={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,t.name=this.name,Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let c=this.parameters;for(let l in c)c[l]!==void 0&&(t[l]=c[l]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let n=this.attributes;for(let c in n){let l=n[c];t.data.attributes[c]=l.toJSON(t.data)}let s={},r=!1;for(let c in this.morphAttributes){let l=this.morphAttributes[c],h=[];for(let p=0,u=l.length;p<u;p++){let m=l[p];h.push(m.toJSON(t.data))}h.length>0&&(s[c]=h,r=!0)}r&&(t.data.morphAttributes=s,t.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(t.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(t.data.boundingSphere=o.toJSON()),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let n=t.index;n!==null&&this.setIndex(n.clone());let s=t.attributes;for(let l in s){let h=s[l];this.setAttribute(l,h.clone(e))}let r=t.morphAttributes;for(let l in r){let h=[],p=r[l];for(let u=0,m=p.length;u<m;u++)h.push(p[u].clone(e));this.morphAttributes[l]=h}this.morphTargetsRelative=t.morphTargetsRelative;let a=t.groups;for(let l=0,h=a.length;l<h;l++){let p=a[l];this.addGroup(p.start,p.count,p.materialIndex)}let o=t.boundingBox;o!==null&&(this.boundingBox=o.clone());let c=t.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this._transformed=t._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}};var nc=new J,Ku=new J,Qu=new te,Un=class{constructor(t=new J(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,n,s){return this.normal.set(t,e,n),this.constant=s,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,n){let s=nc.subVectors(n,e).cross(Ku.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(s,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e,n=!0){let s=t.delta(nc),r=this.normal.dot(s);if(r===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let a=-(t.start.dot(this.normal)+this.constant)/r;return n===!0&&(a<0||a>1)?null:e.copy(t.start).addScaledVector(s,a)}intersectsLine(t){let e=this.distanceToPoint(t.start),n=this.distanceToPoint(t.end);return e<0&&n>0||n<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let n=e||Qu.getNormalMatrix(t),s=this.coplanarPoint(nc).applyMatrix4(t),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(t){return this.normal.fromArray(t.normal),this.constant=t.constant,this}},ju=0,Mi=class extends Yn{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:ju++}),this.uuid=hr(),this.name="",this.type="Material",this.blending=Ms,this.side=On,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=_c,this.blendDst=xc,this.blendEquation=Vi,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new ne(0,0,0),this.blendAlpha=0,this.depthFunc=hs,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Mh,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=ea,this.stencilZFail=ea,this.stencilZPass=ea,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let n=t[e];if(n===void 0){Qt(`Material: parameter '${e}' has value of undefined.`);continue}let s=this[e];if(s===void 0){Qt(`Material: '${e}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector2&&n&&n.isVector2||s&&s.isEuler&&n&&n.isEuler||s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(t).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(t).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(t).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(t).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(t).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(t).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(t).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(t).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let a=[];for(let o in r){let c=r[o];delete c.metadata,a.push(c)}return a}if(e){let r=s(t.textures),a=s(t.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}fromJSON(t,e){if(t.uuid!==void 0&&(this.uuid=t.uuid),t.name!==void 0&&(this.name=t.name),t.color!==void 0&&this.color!==void 0&&this.color.setHex(t.color),t.roughness!==void 0&&(this.roughness=t.roughness),t.metalness!==void 0&&(this.metalness=t.metalness),t.sheen!==void 0&&(this.sheen=t.sheen),t.sheenColor!==void 0&&(this.sheenColor=new ne().setHex(t.sheenColor)),t.sheenRoughness!==void 0&&(this.sheenRoughness=t.sheenRoughness),t.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(t.emissive),t.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(t.specular),t.specularIntensity!==void 0&&(this.specularIntensity=t.specularIntensity),t.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(t.specularColor),t.shininess!==void 0&&(this.shininess=t.shininess),t.clearcoat!==void 0&&(this.clearcoat=t.clearcoat),t.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=t.clearcoatRoughness),t.diffuseRoughness!==void 0&&(this.diffuseRoughness=t.diffuseRoughness),t.dispersion!==void 0&&(this.dispersion=t.dispersion),t.retroreflectivity!==void 0&&(this.retroreflectivity=t.retroreflectivity),t.iridescence!==void 0&&(this.iridescence=t.iridescence),t.iridescenceIOR!==void 0&&(this.iridescenceIOR=t.iridescenceIOR),t.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=t.iridescenceThicknessMinimum),t.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=t.iridescenceThicknessMaximum),t.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=t.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=t.iridescenceThicknessRange[1]),t.transmission!==void 0&&(this.transmission=t.transmission),t.thickness!==void 0&&(this.thickness=t.thickness),t.attenuationDistance!==void 0&&(this.attenuationDistance=t.attenuationDistance===null?1/0:t.attenuationDistance),t.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(t.attenuationColor),t.anisotropy!==void 0&&(this.anisotropy=t.anisotropy),t.anisotropyRotation!==void 0&&(this.anisotropyRotation=t.anisotropyRotation),t.fog!==void 0&&(this.fog=t.fog),t.flatShading!==void 0&&(this.flatShading=t.flatShading),t.blending!==void 0&&(this.blending=t.blending),t.combine!==void 0&&(this.combine=t.combine),t.side!==void 0&&(this.side=t.side),t.shadowSide!==void 0&&(this.shadowSide=t.shadowSide),t.opacity!==void 0&&(this.opacity=t.opacity),t.transparent!==void 0&&(this.transparent=t.transparent),t.alphaTest!==void 0&&(this.alphaTest=t.alphaTest),t.alphaHash!==void 0&&(this.alphaHash=t.alphaHash),t.depthFunc!==void 0&&(this.depthFunc=t.depthFunc),t.depthTest!==void 0&&(this.depthTest=t.depthTest),t.depthWrite!==void 0&&(this.depthWrite=t.depthWrite),t.colorWrite!==void 0&&(this.colorWrite=t.colorWrite),t.clippingPlanes!==void 0&&(this.clippingPlanes=t.clippingPlanes.map(n=>new Un().fromJSON(n))),t.clipIntersection!==void 0&&(this.clipIntersection=t.clipIntersection),t.clipShadows!==void 0&&(this.clipShadows=t.clipShadows),t.depthPacking!==void 0&&(this.depthPacking=t.depthPacking),t.blendSrc!==void 0&&(this.blendSrc=t.blendSrc),t.blendDst!==void 0&&(this.blendDst=t.blendDst),t.blendEquation!==void 0&&(this.blendEquation=t.blendEquation),t.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=t.blendSrcAlpha),t.blendDstAlpha!==void 0&&(this.blendDstAlpha=t.blendDstAlpha),t.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=t.blendEquationAlpha),t.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(t.blendColor),t.blendAlpha!==void 0&&(this.blendAlpha=t.blendAlpha),t.stencilWriteMask!==void 0&&(this.stencilWriteMask=t.stencilWriteMask),t.stencilFunc!==void 0&&(this.stencilFunc=t.stencilFunc),t.stencilRef!==void 0&&(this.stencilRef=t.stencilRef),t.stencilFuncMask!==void 0&&(this.stencilFuncMask=t.stencilFuncMask),t.stencilFail!==void 0&&(this.stencilFail=t.stencilFail),t.stencilZFail!==void 0&&(this.stencilZFail=t.stencilZFail),t.stencilZPass!==void 0&&(this.stencilZPass=t.stencilZPass),t.stencilWrite!==void 0&&(this.stencilWrite=t.stencilWrite),t.wireframe!==void 0&&(this.wireframe=t.wireframe),t.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=t.wireframeLinewidth),t.wireframeLinecap!==void 0&&(this.wireframeLinecap=t.wireframeLinecap),t.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=t.wireframeLinejoin),t.rotation!==void 0&&(this.rotation=t.rotation),t.linewidth!==void 0&&(this.linewidth=t.linewidth),t.linecap!==void 0&&(this.linecap=t.linecap),t.linejoin!==void 0&&(this.linejoin=t.linejoin),t.dashSize!==void 0&&(this.dashSize=t.dashSize),t.gapSize!==void 0&&(this.gapSize=t.gapSize),t.scale!==void 0&&(this.scale=t.scale),t.polygonOffset!==void 0&&(this.polygonOffset=t.polygonOffset),t.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=t.polygonOffsetFactor),t.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=t.polygonOffsetUnits),t.dithering!==void 0&&(this.dithering=t.dithering),t.alphaToCoverage!==void 0&&(this.alphaToCoverage=t.alphaToCoverage),t.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=t.premultipliedAlpha),t.forceSinglePass!==void 0&&(this.forceSinglePass=t.forceSinglePass),t.allowOverride!==void 0&&(this.allowOverride=t.allowOverride),t.visible!==void 0&&(this.visible=t.visible),t.toneMapped!==void 0&&(this.toneMapped=t.toneMapped),t.userData!==void 0&&(this.userData=t.userData),t.vertexColors!==void 0&&(typeof t.vertexColors=="number"?this.vertexColors=t.vertexColors>0:this.vertexColors=t.vertexColors),t.size!==void 0&&(this.size=t.size),t.sizeAttenuation!==void 0&&(this.sizeAttenuation=t.sizeAttenuation),t.map!==void 0&&(this.map=e[t.map]||null),t.matcap!==void 0&&(this.matcap=e[t.matcap]||null),t.alphaMap!==void 0&&(this.alphaMap=e[t.alphaMap]||null),t.bumpMap!==void 0&&(this.bumpMap=e[t.bumpMap]||null),t.bumpScale!==void 0&&(this.bumpScale=t.bumpScale),t.normalMap!==void 0&&(this.normalMap=e[t.normalMap]||null),t.normalMapType!==void 0&&(this.normalMapType=t.normalMapType),t.normalScale!==void 0){let n=t.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new he().fromArray(n)}return t.displacementMap!==void 0&&(this.displacementMap=e[t.displacementMap]||null),t.displacementScale!==void 0&&(this.displacementScale=t.displacementScale),t.displacementBias!==void 0&&(this.displacementBias=t.displacementBias),t.roughnessMap!==void 0&&(this.roughnessMap=e[t.roughnessMap]||null),t.metalnessMap!==void 0&&(this.metalnessMap=e[t.metalnessMap]||null),t.emissiveMap!==void 0&&(this.emissiveMap=e[t.emissiveMap]||null),t.emissiveIntensity!==void 0&&(this.emissiveIntensity=t.emissiveIntensity),t.specularMap!==void 0&&(this.specularMap=e[t.specularMap]||null),t.specularIntensityMap!==void 0&&(this.specularIntensityMap=e[t.specularIntensityMap]||null),t.specularColorMap!==void 0&&(this.specularColorMap=e[t.specularColorMap]||null),t.envMap!==void 0&&(this.envMap=e[t.envMap]||null),t.envMapRotation!==void 0&&this.envMapRotation.fromArray(t.envMapRotation),t.envMapIntensity!==void 0&&(this.envMapIntensity=t.envMapIntensity),t.reflectivity!==void 0&&(this.reflectivity=t.reflectivity),t.refractionRatio!==void 0&&(this.refractionRatio=t.refractionRatio),t.lightMap!==void 0&&(this.lightMap=e[t.lightMap]||null),t.lightMapIntensity!==void 0&&(this.lightMapIntensity=t.lightMapIntensity),t.aoMap!==void 0&&(this.aoMap=e[t.aoMap]||null),t.aoMapIntensity!==void 0&&(this.aoMapIntensity=t.aoMapIntensity),t.gradientMap!==void 0&&(this.gradientMap=e[t.gradientMap]||null),t.clearcoatMap!==void 0&&(this.clearcoatMap=e[t.clearcoatMap]||null),t.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=e[t.clearcoatRoughnessMap]||null),t.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=e[t.clearcoatNormalMap]||null),t.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new he().fromArray(t.clearcoatNormalScale)),t.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=e[t.diffuseRoughnessMap]||null),t.iridescenceMap!==void 0&&(this.iridescenceMap=e[t.iridescenceMap]||null),t.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=e[t.iridescenceThicknessMap]||null),t.transmissionMap!==void 0&&(this.transmissionMap=e[t.transmissionMap]||null),t.thicknessMap!==void 0&&(this.thicknessMap=e[t.thicknessMap]||null),t.anisotropyMap!==void 0&&(this.anisotropyMap=e[t.anisotropyMap]||null),t.sheenColorMap!==void 0&&(this.sheenColorMap=e[t.sheenColorMap]||null),t.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=e[t.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,n=null;if(e!==null){let s=e.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=e[r].clone()}return this.clippingPlanes=n,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.allowOverride=t.allowOverride,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}};var si=new J,ic=new J,Or=new J,Br=new J,ma=class{constructor(t=new J,e=new J(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,si)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let n=e.dot(this.direction);return n<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=si.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(si.copy(this.origin).addScaledVector(this.direction,e),si.distanceToSquared(t))}distanceSqToSegment(t,e,n,s){ic.copy(t).add(e).multiplyScalar(.5),Or.copy(e).sub(t).normalize(),Br.copy(this.origin).sub(ic);let r=t.distanceTo(e)*.5,a=-this.direction.dot(Or),o=Br.dot(this.direction),c=-Br.dot(Or),l=Br.lengthSq(),h=Math.abs(1-a*a),p,u,m,g;if(h>0)if(p=a*c-o,u=a*o-c,g=r*h,p>=0)if(u>=-g)if(u<=g){let x=1/h;p*=x,u*=x,m=p*(p+a*u+2*o)+u*(a*p+u+2*c)+l}else u=r,p=Math.max(0,-(a*u+o)),m=-p*p+u*(u+2*c)+l;else u=-r,p=Math.max(0,-(a*u+o)),m=-p*p+u*(u+2*c)+l;else u<=-g?(p=Math.max(0,-(-a*r+o)),u=p>0?-r:Math.min(Math.max(-r,-c),r),m=-p*p+u*(u+2*c)+l):u<=g?(p=0,u=Math.min(Math.max(-r,-c),r),m=u*(u+2*c)+l):(p=Math.max(0,-(a*r+o)),u=p>0?r:Math.min(Math.max(-r,-c),r),m=-p*p+u*(u+2*c)+l);else u=a>0?-r:r,p=Math.max(0,-(a*u+o)),m=-p*p+u*(u+2*c)+l;return n&&n.copy(this.origin).addScaledVector(this.direction,p),s&&s.copy(ic).addScaledVector(Or,u),m}intersectSphere(t,e){if(t.radius<0)return null;si.subVectors(t.center,this.origin);let n=si.dot(this.direction),s=si.dot(si)-n*n,r=t.radius*t.radius;if(s>r)return null;let a=Math.sqrt(r-s),o=n-a,c=n+a;return c<0?null:o<0?this.at(c,e):this.at(o,e)}intersectsSphere(t){return t.radius<0?!1:this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(t.normal)+t.constant)/e;return n>=0?n:null}intersectPlane(t,e){let n=this.distanceToPlane(t);return n===null?null:this.at(n,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let n,s,r,a,o,c,l=1/this.direction.x,h=1/this.direction.y,p=1/this.direction.z,u=this.origin;return l>=0?(n=(t.min.x-u.x)*l,s=(t.max.x-u.x)*l):(n=(t.max.x-u.x)*l,s=(t.min.x-u.x)*l),h>=0?(r=(t.min.y-u.y)*h,a=(t.max.y-u.y)*h):(r=(t.max.y-u.y)*h,a=(t.min.y-u.y)*h),n>a||r>s||((r>n||isNaN(n))&&(n=r),(a<s||isNaN(s))&&(s=a),p>=0?(o=(t.min.z-u.z)*p,c=(t.max.z-u.z)*p):(o=(t.max.z-u.z)*p,c=(t.min.z-u.z)*p),n>c||o>s)||((o>n||n!==n)&&(n=o),(c<s||s!==s)&&(s=c),s<0)?null:this.at(n>=0?n:s,e)}intersectsBox(t){return this.intersectBox(t,si)!==null}intersectTriangle(t,e,n,s,r){let a=this.origin,o=this.direction,c=o.x,l=o.y,h=o.z,p=t.x-a.x,u=t.y-a.y,m=t.z-a.z,g=e.x-a.x,x=e.y-a.y,d=e.z-a.z,f=n.x-a.x,M=n.y-a.y,A=n.z-a.z,v=Math.abs(c),I=Math.abs(l),S=Math.abs(h),_,E,H,O,U,R,T,w,C,D,F,G;if(v>=I&&v>=S?(H=c,R=p,C=g,G=f,c>=0?(_=l,E=h,O=u,U=m,T=x,w=d,D=M,F=A):(_=h,E=l,O=m,U=u,T=d,w=x,D=A,F=M)):I>=S?(H=l,R=u,C=x,G=M,l>=0?(_=h,E=c,O=m,U=p,T=d,w=g,D=A,F=f):(_=c,E=h,O=p,U=m,T=g,w=d,D=f,F=A)):(H=h,R=m,C=d,G=A,h>=0?(_=c,E=l,O=p,U=u,T=g,w=x,D=f,F=M):(_=l,E=c,O=u,U=p,T=x,w=g,D=M,F=f)),H===0)return null;let N=_/H,z=E/H,X=1/H,V=O-N*R,Q=U-z*R,k=T-N*C,q=w-z*C,et=D-N*G,st=F-z*G,nt=et*q-st*k,ut=V*st-Q*et,_t=k*Q-q*V;if(s){if(nt<0||ut<0||_t<0)return null}else if((nt<0||ut<0||_t<0)&&(nt>0||ut>0||_t>0))return null;let ot=nt+ut+_t;if(ot===0)return null;let Mt=X*(nt*R+ut*C+_t*G);return(ot>0?Mt<0:Mt>0)?null:this.at(Mt/ot,r)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Bi=class extends Mi{constructor(t){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new ne(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new cn,this.combine=vc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}},Nl=new Ce,Fi=new ma,zr=new ms,Ul=new J,Gr=new J,kr=new J,Vr=new J,Fl=new J,Ol=new J,Bl=new J,Hr=new he,Wr=new he,qr=new he,sc=new Re,Xr=new Re,zl=new J,Yr=new J,jt=class extends ln{constructor(t=new wn,e=new Bi){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0?this.morphTargetInfluences=t.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,t.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this.count=t.count,this}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let s=e[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(t,e){return this.getVertexAttribute("position",t,e)}getVertexAttribute(t,e,n){let s=this.geometry,r=s.attributes[t],a=s.morphAttributes[t],o=s.morphTargetsRelative;n.fromBufferAttribute(r,e);let c=this.morphTargetInfluences;if(a&&c){Xr.setScalar(0);for(let l=0,h=a.length;l<h;l++){let p=c[l];p!==0&&(sc.fromBufferAttribute(a[l],e),o?Xr.addScaledVector(sc,p):Xr.addScaledVector(sc.sub(n),p))}n.add(Xr)}return n}intersectsFrustum(t){return t.intersectsObject(this)}raycast(t,e){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),zr.copy(n.boundingSphere),zr.applyMatrix4(r),Fi.copy(t.ray).recast(t.near),!(zr.containsPoint(Fi.origin)===!1&&(Fi.intersectSphere(zr,Ul)===null||Fi.origin.distanceToSquared(Ul)>(t.far-t.near)**2))&&(Nl.copy(r).invert(),Fi.copy(t.ray).applyMatrix4(Nl),!(n.boundingBox!==null&&Fi.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(t,e,Fi)))}_computeIntersections(t,e,n){let s,r=this.geometry,a=this.material,o=r.index,c=r.attributes.position,l=r.attributes.uv,h=r.attributes.uv1,p=r.attributes.normal,u=r.groups,m=r.drawRange;if(o!==null)if(Array.isArray(a))for(let g=0,x=u.length;g<x;g++){let d=u[g],f=a[d.materialIndex],M=Math.max(d.start,m.start),A=Math.min(o.count,Math.min(d.start+d.count,m.start+m.count));for(let v=M,I=A;v<I;v+=3){let S=o.getX(v),_=o.getX(v+1),E=o.getX(v+2);s=Zr(this,f,t,n,l,h,p,S,_,E),s&&(s.faceIndex=Math.floor(v/3),s.face.materialIndex=d.materialIndex,e.push(s))}}else{let g=Math.max(0,m.start),x=Math.min(o.count,m.start+m.count);for(let d=g,f=x;d<f;d+=3){let M=o.getX(d),A=o.getX(d+1),v=o.getX(d+2);s=Zr(this,a,t,n,l,h,p,M,A,v),s&&(s.faceIndex=Math.floor(d/3),e.push(s))}}else if(c!==void 0)if(Array.isArray(a))for(let g=0,x=u.length;g<x;g++){let d=u[g],f=a[d.materialIndex],M=Math.max(d.start,m.start),A=Math.min(c.count,Math.min(d.start+d.count,m.start+m.count));for(let v=M,I=A;v<I;v+=3){let S=v,_=v+1,E=v+2;s=Zr(this,f,t,n,l,h,p,S,_,E),s&&(s.faceIndex=Math.floor(v/3),s.face.materialIndex=d.materialIndex,e.push(s))}}else{let g=Math.max(0,m.start),x=Math.min(c.count,m.start+m.count);for(let d=g,f=x;d<f;d+=3){let M=d,A=d+1,v=d+2;s=Zr(this,a,t,n,l,h,p,M,A,v),s&&(s.faceIndex=Math.floor(d/3),e.push(s))}}}};function tf(i,t,e,n,s,r,a,o){let c;if(t.side===Je?c=n.intersectTriangle(a,r,s,!0,o):c=n.intersectTriangle(s,r,a,t.side===On,o),c===null)return null;Yr.copy(o),Yr.applyMatrix4(i.matrixWorld);let l=e.ray.origin.distanceTo(Yr);return l<e.near||l>e.far?null:{distance:l,point:Yr.clone(),object:i}}function Zr(i,t,e,n,s,r,a,o,c,l){i.getVertexAttribute("position",o,Gr),i.getVertexAttribute("position",c,kr),i.getVertexAttribute("position",l,Vr);let h=tf(i,t,e,n,Gr,kr,Vr,zl);if(h){let p=new J;Hs.getBarycoord(zl,Gr,kr,Vr,p),s&&(i.getVertexAttribute("uv",o,Hr),i.getVertexAttribute("uv",c,Wr),i.getVertexAttribute("uv",l,qr),h.uv=new he().addScaledVector(Hr,p.x).addScaledVector(Wr,p.y).addScaledVector(qr,p.z)),r&&(i.getVertexAttribute("uv1",o,Hr),i.getVertexAttribute("uv1",c,Wr),i.getVertexAttribute("uv1",l,qr),h.uv1=new he().addScaledVector(Hr,p.x).addScaledVector(Wr,p.y).addScaledVector(qr,p.z)),a&&(i.getVertexAttribute("normal",o,Fl),i.getVertexAttribute("normal",c,Ol),i.getVertexAttribute("normal",l,Bl),h.normal=new J().addScaledVector(Fl,p.x).addScaledVector(Ol,p.y).addScaledVector(Bl,p.z),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let u={a:o,b:c,c:l,normal:new J,materialIndex:0};Hs.getNormal(Gr,kr,Vr,u.normal),h.face=u,h.barycoord=p}return h}var yi=class extends on{constructor(t=null,e=1,n=1,s,r,a,o,c,l=Ne,h=Ne,p,u){super(null,a,o,c,l,h,s,r,p,u),this.isDataTexture=!0,this.image={data:t,width:e,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Oi=new ms,ef=new he(.5,.5),Jr=new J,bi=class{constructor(t=new Un,e=new Un,n=new Un,s=new Un,r=new Un,a=new Un){this.planes=[t,e,n,s,r,a]}set(t,e,n,s,r,a){let o=this.planes;return o[0].copy(t),o[1].copy(e),o[2].copy(n),o[3].copy(s),o[4].copy(r),o[5].copy(a),this}copy(t){let e=this.planes;for(let n=0;n<6;n++)e[n].copy(t.planes[n]);return this}setFromProjectionMatrix(t,e=Sn,n=!1){let s=this.planes,r=t.elements,a=r[0],o=r[1],c=r[2],l=r[3],h=r[4],p=r[5],u=r[6],m=r[7],g=r[8],x=r[9],d=r[10],f=r[11],M=r[12],A=r[13],v=r[14],I=r[15];if(s[0].setComponents(l-a,m-h,f-g,I-M).normalize(),s[1].setComponents(l+a,m+h,f+g,I+M).normalize(),s[2].setComponents(l+o,m+p,f+x,I+A).normalize(),s[3].setComponents(l-o,m-p,f-x,I-A).normalize(),n)s[4].setComponents(c,u,d,v).normalize(),s[5].setComponents(l-c,m-u,f-d,I-v).normalize();else if(s[4].setComponents(l-c,m-u,f-d,I-v).normalize(),e===Sn)s[5].setComponents(l+c,m+u,f+d,I+v).normalize();else if(e===us)s[5].setComponents(c,u,d,v).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),Oi.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),Oi.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(Oi)}intersectsSprite(t){Oi.center.set(0,0,0);let e=ef.distanceTo(t.center);return Oi.radius=.7071067811865476+e,Oi.applyMatrix4(t.matrixWorld),this.intersectsSphere(Oi)}intersectsSphere(t){let e=this.planes,n=t.center,s=-t.radius;for(let r=0;r<6;r++)if(e[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(t){let e=this.planes;for(let n=0;n<6;n++){let s=e[n];if(Jr.x=s.normal.x>0?t.max.x:t.min.x,Jr.y=s.normal.y>0?t.max.y:t.min.y,Jr.z=s.normal.z>0?t.max.z:t.min.z,s.distanceToPoint(Jr)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let n=0;n<6;n++)if(e[n].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},Gl=new Ce,ga=class i{constructor(){this.coordinateSystem=Sn,this._frustums=[],this._count=0}setFromArrayCamera(t){let e=t.cameras,n=this._frustums;for(let s=0;s<e.length;s++){let r=e[s];Gl.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[s]===void 0&&(n[s]=new bi),n[s].setFromProjectionMatrix(Gl,r.coordinateSystem,r.reversedDepth)}return this._count=e.length,this}getFrustum(t){return this._frustums[t]}intersectsObject(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsObject(t))return!0;return!1}intersectsSprite(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsSprite(t))return!0;return!1}intersectsSphere(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsSphere(t))return!0;return!1}intersectsBox(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsBox(t))return!0;return!1}containsPoint(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].containsPoint(t))return!0;return!1}copy(t){this.coordinateSystem=t.coordinateSystem;let e=this._frustums,n=t._frustums;for(let s=0;s<t._count;s++)e[s]===void 0&&(e[s]=new bi),e[s].copy(n[s]);return this._count=t._count,this}clone(){return new i().copy(this)}};var Xs=class extends on{constructor(t=[],e=ci,n,s,r,a,o,c,l,h){super(t,e,n,s,r,a,o,c,l,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}};var ai=class extends on{constructor(t,e,n=Bn,s,r,a,o=Ne,c=Ne,l,h=Xn,p=1){if(h!==Xn&&h!==$n)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let u={width:t,height:e,depth:p};super(u,s,r,a,o,c,h,n,l),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.source=new ds(Object.assign({},t.image)),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return e.compareFunction=this.compareFunction,e}},Ys=class extends ai{constructor(t,e=Bn,n=ci,s,r,a=Ne,o=Ne,c,l=Xn){let h={width:t,height:t,depth:1},p=[h,h,h,h,h,h];super(t,t,e,n,s,r,a,o,c,l),this.image=p,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(t){this.image=t}},Zs=class extends on{constructor(t=null){super(),this.sourceTexture=t,this.isExternalTexture=!0}copy(t){return super.copy(t),this.sourceTexture=t.sourceTexture,this}},gs=class i extends wn{constructor(t=1,e=1,n=1,s=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:n,widthSegments:s,heightSegments:r,depthSegments:a};let o=this;s=Math.floor(s),r=Math.floor(r),a=Math.floor(a);let c=[],l=[],h=[],p=[],u=0,m=0;g("z","y","x",-1,-1,n,e,t,a,r,0),g("z","y","x",1,-1,n,e,-t,a,r,1),g("x","z","y",1,1,t,n,e,s,a,2),g("x","z","y",1,-1,t,n,-e,s,a,3),g("x","y","z",1,-1,t,e,n,s,r,4),g("x","y","z",-1,-1,t,e,-n,s,r,5),this.setIndex(c),this.setAttribute("position",new Ze(l,3)),this.setAttribute("normal",new Ze(h,3)),this.setAttribute("uv",new Ze(p,2));function g(x,d,f,M,A,v,I,S,_,E,H){let O=v/_,U=I/E,R=v/2,T=I/2,w=S/2,C=_+1,D=E+1,F=0,G=0,N=new J;for(let z=0;z<D;z++){let X=z*U-T;for(let V=0;V<C;V++){let Q=V*O-R;N[x]=Q*M,N[d]=X*A,N[f]=w,l.push(N.x,N.y,N.z),N[x]=0,N[d]=0,N[f]=S>0?1:-1,h.push(N.x,N.y,N.z),p.push(V/_),p.push(1-z/E),F+=1}}for(let z=0;z<E;z++)for(let X=0;X<_;X++){let V=u+X+C*z,Q=u+X+C*(z+1),k=u+(X+1)+C*(z+1),q=u+(X+1)+C*z;c.push(V,Q,q),c.push(Q,k,q),G+=6}o.addGroup(m,G,H),m+=G,u+=F}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};var Js=class i extends wn{constructor(t=1,e=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:n,heightSegments:s};let r=t/2,a=e/2,o=Math.floor(n),c=Math.floor(s),l=o+1,h=c+1,p=t/o,u=e/c,m=[],g=[],x=[],d=[];for(let f=0;f<h;f++){let M=f*u-a;for(let A=0;A<l;A++){let v=A*p-r;g.push(v,-M,0),x.push(0,0,1),d.push(A/o),d.push(1-f/c)}}for(let f=0;f<c;f++)for(let M=0;M<o;M++){let A=M+l*f,v=M+l*(f+1),I=M+1+l*(f+1),S=M+1+l*f;m.push(A,v,S),m.push(v,I,S)}this.setIndex(m),this.setAttribute("position",new Ze(g,3)),this.setAttribute("normal",new Ze(x,3)),this.setAttribute("uv",new Ze(d,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.widthSegments,t.heightSegments)}};var rn=class i extends wn{constructor(t=1,e=32,n=16,s=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:n,phiStart:s,phiLength:r,thetaStart:a,thetaLength:o},e=Math.max(3,Math.floor(e)),n=Math.max(2,Math.floor(n));let c=Math.min(a+o,Math.PI),l=0,h=[],p=new J,u=new J,m=[],g=[],x=[],d=[];for(let f=0;f<=n;f++){let M=[],A=f/n,v=a+A*o,I=t*Math.cos(v),S=Math.sqrt(t*t-I*I),_=0;f===0&&a===0?_=.5/e:f===n&&c===Math.PI&&(_=-.5/e);for(let E=0;E<=e;E++){let H=E/e,O=s+H*r;p.x=-S*Math.cos(O),p.y=I,p.z=S*Math.sin(O),g.push(p.x,p.y,p.z),u.copy(p).normalize(),x.push(u.x,u.y,u.z),d.push(H+_,1-A),M.push(l++)}h.push(M)}for(let f=0;f<n;f++)for(let M=0;M<e;M++){let A=h[f][M+1],v=h[f][M],I=h[f+1][M],S=h[f+1][M+1];(f!==0||a>0)&&m.push(A,v,S),(f!==n-1||c<Math.PI)&&m.push(v,I,S)}this.setIndex(m),this.setAttribute("position",new Ze(g,3)),this.setAttribute("normal",new Ze(x,3)),this.setAttribute("uv",new Ze(d,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}};var _s=class i extends wn{constructor(t=1,e=.4,n=12,s=48,r=Math.PI*2,a=0,o=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:t,tube:e,radialSegments:n,tubularSegments:s,arc:r,thetaStart:a,thetaLength:o},n=Math.floor(n),s=Math.floor(s);let c=[],l=[],h=[],p=[],u=new J,m=new J,g=new J;for(let x=0;x<=n;x++){let d=a+x/n*o;for(let f=0;f<=s;f++){let M=f/s*r;m.x=(t+e*Math.cos(d))*Math.cos(M),m.y=(t+e*Math.cos(d))*Math.sin(M),m.z=e*Math.sin(d),l.push(m.x,m.y,m.z),u.x=t*Math.cos(M),u.y=t*Math.sin(M),g.subVectors(m,u).normalize(),h.push(g.x,g.y,g.z),p.push(f/s),p.push(x/n)}}for(let x=1;x<=n;x++)for(let d=1;d<=s;d++){let f=(s+1)*x+d-1,M=(s+1)*(x-1)+d-1,A=(s+1)*(x-1)+d,v=(s+1)*x+d;c.push(f,M,v),c.push(M,A,v)}this.setIndex(c),this.setAttribute("position",new Ze(l,3)),this.setAttribute("normal",new Ze(h,3)),this.setAttribute("uv",new Ze(p,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.tube,t.radialSegments,t.tubularSegments,t.arc,t.thetaStart,t.thetaLength)}};function Wi(i){let t={};for(let e in i){t[e]={};for(let n in i[e]){let s=i[e][n];if(kl(s))s.isRenderTargetTexture?(Qt("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][n]=null):t[e][n]=s.clone();else if(Array.isArray(s))if(kl(s[0])){let r=[];for(let a=0,o=s.length;a<o;a++)r[a]=s[a].clone();t[e][n]=r}else t[e][n]=s.slice();else t[e][n]=s}}return t}function tn(i){let t={};for(let e=0;e<i.length;e++){let n=Wi(i[e]);for(let s in n)t[s]=n[s]}return t}function kl(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function nf(i){let t=[];for(let e=0;e<i.length;e++)t.push(i[e].clone());return t}function kc(i){let t=i.getRenderTarget();return t===null?i.outputColorSpace:t.isXRRenderTarget===!0?t.texture.colorSpace:xe.workingColorSpace}var Lh={clone:Wi,merge:tn},sf=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,rf=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Zn=class extends Mi{constructor(t){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=sf,this.fragmentShader=rf,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=Wi(t.uniforms),this.uniformsGroups=nf(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.linewidth=t.linewidth,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this.defaultAttributeValues=Object.assign({},t.defaultAttributeValues),this.index0AttributeName=t.index0AttributeName,this.uniformsNeedUpdate=t.uniformsNeedUpdate,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let s in this.uniforms){let a=this.uniforms[s].value;a&&a.isTexture?e.uniforms[s]={type:"t",value:a.toJSON(t).uuid}:a&&a.isColor?e.uniforms[s]={type:"c",value:a.getHex()}:a&&a.isVector2?e.uniforms[s]={type:"v2",value:a.toArray()}:a&&a.isVector3?e.uniforms[s]={type:"v3",value:a.toArray()}:a&&a.isVector4?e.uniforms[s]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?e.uniforms[s]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?e.uniforms[s]={type:"m4",value:a.toArray()}:e.uniforms[s]={value:a}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(e.extensions=n),e}fromJSON(t,e){if(super.fromJSON(t,e),t.uniforms!==void 0)for(let n in t.uniforms){let s=t.uniforms[n];switch(this.uniforms[n]={},s.type){case"t":this.uniforms[n].value=e[s.value]||null;break;case"c":this.uniforms[n].value=new ne().setHex(s.value);break;case"v2":this.uniforms[n].value=new he().fromArray(s.value);break;case"v3":this.uniforms[n].value=new J().fromArray(s.value);break;case"v4":this.uniforms[n].value=new Re().fromArray(s.value);break;case"m3":this.uniforms[n].value=new te().fromArray(s.value);break;case"m4":this.uniforms[n].value=new Ce().fromArray(s.value);break;default:this.uniforms[n].value=s.value}}if(t.defines!==void 0&&(this.defines=t.defines),t.vertexShader!==void 0&&(this.vertexShader=t.vertexShader),t.fragmentShader!==void 0&&(this.fragmentShader=t.fragmentShader),t.glslVersion!==void 0&&(this.glslVersion=t.glslVersion),t.extensions!==void 0)for(let n in t.extensions)this.extensions[n]=t.extensions[n];return t.lights!==void 0&&(this.lights=t.lights),t.clipping!==void 0&&(this.clipping=t.clipping),this}},_a=class extends Zn{constructor(t){super(t),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},xa=class extends Mi{constructor(t){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new ne(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new ne(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=_o,this.normalScale=new he(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new cn,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.defines={STANDARD:""},this.color.copy(t.color),this.roughness=t.roughness,this.metalness=t.metalness,this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.roughnessMap=t.roughnessMap,this.metalnessMap=t.metalnessMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.envMapIntensity=t.envMapIntensity,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}},oi=class extends xa{constructor(t){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new he(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new ne(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new ne(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new ne(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(t)}get anisotropy(){return this._anisotropy}set anisotropy(t){this._anisotropy>0!=t>0&&this.version++,this._anisotropy=t}get clearcoat(){return this._clearcoat}set clearcoat(t){this._clearcoat>0!=t>0&&this.version++,this._clearcoat=t}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(t){this._diffuseRoughness>0!=t>0&&this.version++,this._diffuseRoughness=t}get iridescence(){return this._iridescence}set iridescence(t){this._iridescence>0!=t>0&&this.version++,this._iridescence=t}get dispersion(){return this._dispersion}set dispersion(t){this._dispersion>0!=t>0&&this.version++,this._dispersion=t}get reflectivity(){return pe(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(t){this.ior=(1+.4*t)/(1-.4*t)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(t){this._retroreflectivity>0!=t>0&&this.version++,this._retroreflectivity=t}get sheen(){return this._sheen}set sheen(t){this._sheen>0!=t>0&&this.version++,this._sheen=t}get transmission(){return this._transmission}set transmission(t){this._transmission>0!=t>0&&this.version++,this._transmission=t}get iridescenceThicknessRange(){return Tn('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(t){Tn('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=t[0],this.iridescenceThicknessMaximum=t[1]}copy(t){return super.copy(t),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=t.anisotropy,this.anisotropyRotation=t.anisotropyRotation,this.anisotropyMap=t.anisotropyMap,this.clearcoat=t.clearcoat,this.clearcoatMap=t.clearcoatMap,this.clearcoatRoughness=t.clearcoatRoughness,this.clearcoatRoughnessMap=t.clearcoatRoughnessMap,this.clearcoatNormalMap=t.clearcoatNormalMap,this.clearcoatNormalScale.copy(t.clearcoatNormalScale),this.diffuseRoughness=t.diffuseRoughness,this.diffuseRoughnessMap=t.diffuseRoughnessMap,this.dispersion=t.dispersion,this.ior=t.ior,this.iridescence=t.iridescence,this.iridescenceMap=t.iridescenceMap,this.iridescenceIOR=t.iridescenceIOR,this.iridescenceThicknessMinimum=t.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=t.iridescenceThicknessMaximum,this.iridescenceThicknessMap=t.iridescenceThicknessMap,this.retroreflectivity=t.retroreflectivity,this.sheen=t.sheen,this.sheenColor.copy(t.sheenColor),this.sheenColorMap=t.sheenColorMap,this.sheenRoughness=t.sheenRoughness,this.sheenRoughnessMap=t.sheenRoughnessMap,this.transmission=t.transmission,this.transmissionMap=t.transmissionMap,this.thickness=t.thickness,this.thicknessMap=t.thicknessMap,this.attenuationDistance=t.attenuationDistance,this.attenuationColor.copy(t.attenuationColor),this.specularIntensity=t.specularIntensity,this.specularIntensityMap=t.specularIntensityMap,this.specularColor.copy(t.specularColor),this.specularColorMap=t.specularColorMap,this}};var va=class extends Mi{constructor(t){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=xh,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},Ma=class extends Mi{constructor(t){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}};function as(i,t){return!i||i.constructor===t?i:typeof t.BYTES_PER_ELEMENT=="number"?new t(i):Array.prototype.slice.call(i)}function $r(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}var Si=class{constructor(t,e,n,s){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new e.constructor(n),this.sampleValues=e,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,n=this._cachedIndex,s=e[n],r=e[n-1];n:{t:{let a;e:{i:if(!(t<s)){for(let o=n+2;;){if(s===void 0){if(t<r)break i;return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=s,s=e[++n],t<s)break t}a=e.length;break e}if(!(t>=r)){let o=e[1];t<o&&(n=2,r=o);for(let c=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===c)break;if(s=r,r=e[--n-1],t>=r)break t}a=n,n=0;break e}break n}for(;n<a;){let o=n+a>>>1;t<e[o]?a=o:n=o+1}if(s=e[n],r=e[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,t,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=t*s;for(let a=0;a!==s;++a)e[a]=n[r+a];return e}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},ya=class extends Si{constructor(t,e,n,s){super(t,e,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:oc,endingEnd:oc}}intervalChanged_(t,e,n){let s=this.parameterPositions,r=t-2,a=t+1,o=s[r],c=s[a];if(o===void 0)switch(this.getSettings_().endingStart){case cc:r=t,o=2*e-n;break;case lc:r=s.length-2,o=e+s[r]-s[r+1];break;default:r=t,o=n}if(c===void 0)switch(this.getSettings_().endingEnd){case cc:a=t,c=2*n-e;break;case lc:a=1,c=n+s[1]-s[0];break;default:a=t-1,c=e}let l=(n-e)*.5,h=this.valueSize;this._weightPrev=l/(e-o),this._weightNext=l/(c-n),this._offsetPrev=r*h,this._offsetNext=a*h}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,h=this._offsetPrev,p=this._offsetNext,u=this._weightPrev,m=this._weightNext,g=(n-e)/(s-e),x=g*g,d=x*g,f=-u*d+2*u*x-u*g,M=(1+u)*d+(-1.5-2*u)*x+(-.5+u)*g+1,A=(-1-m)*d+(1.5+m)*x+.5*g,v=m*d-m*x;for(let I=0;I!==o;++I)r[I]=f*a[h+I]+M*a[l+I]+A*a[c+I]+v*a[p+I];return r}},ba=class extends Si{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,h=(n-e)/(s-e),p=1-h;for(let u=0;u!==o;++u)r[u]=a[l+u]*p+a[c+u]*h;return r}},Sa=class extends Si{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t){return this.copySampleValue_(t-1)}},Ta=class extends Si{interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,h=this.inTangents,p=this.outTangents;if(!h||!p){let g=(n-e)/(s-e),x=1-g;for(let d=0;d!==o;++d)r[d]=a[l+d]*x+a[c+d]*g;return r}let u=o*2,m=t-1;for(let g=0;g!==o;++g){let x=a[l+g],d=a[c+g],f=m*u+g*2,M=p[f],A=p[f+1],v=t*u+g*2,I=h[v],S=h[v+1],_=of(n,e,M,I,s);r[g]=Dh(_,x,A,S,d)}return r}};function Dh(i,t,e,n,s){let r=1-i;return r*r*r*t+3*r*r*i*e+3*r*i*i*n+i*i*i*s}function af(i,t,e,n,s){let r=1-i;return 3*r*r*(e-t)+6*r*i*(n-e)+3*i*i*(s-n)}function of(i,t,e,n,s){let r=(i-t)/(s-t);for(let a=0;a<8;a++){let o=Dh(r,t,e,n,s)-i;if(Math.abs(o)<1e-10)break;let c=af(r,t,e,n,s);if(Math.abs(c)<1e-10)break;r=Math.max(0,Math.min(1,r-o/c))}return r}var _n=class{constructor(t,e,n,s){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=as(e,this.TimeBufferType),this.values=as(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,n;if(e.toJSON!==this.toJSON)n=e.toJSON(t);else{n={name:t.name,times:as(t.times,Array),values:as(t.values,Array)};let s=t.getInterpolation();s!==t.DefaultInterpolation&&(n.interpolation=s),$r(t.settings)&&(n.settings={inTangents:as(t.settings.inTangents,Array),outTangents:as(t.settings.outTangents,Array)})}return n.type=t.ValueTypeName,n}InterpolantFactoryMethodDiscrete(t){return new Sa(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new ba(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new ya(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodBezier(t){let e=new Ta(this.times,this.values,this.getValueSize(),t);return this.settings&&(e.inTangents=this.settings.inTangents,e.outTangents=this.settings.outTangents),e}setInterpolation(t){let e;switch(t){case Os:e=this.InterpolantFactoryMethodDiscrete;break;case ha:e=this.InterpolantFactoryMethodLinear;break;case ta:e=this.InterpolantFactoryMethodSmooth;break;case ac:e=this.InterpolantFactoryMethodBezier;break}if(e===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Qt("KeyframeTrack:",n),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Os;case this.InterpolantFactoryMethodLinear:return ha;case this.InterpolantFactoryMethodSmooth:return ta;case this.InterpolantFactoryMethodBezier:return ac}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let n=0,s=e.length;n!==s;++n)e[n]+=t;$r(this.settings)&&(Vl(this.settings.inTangents,t),Vl(this.settings.outTangents,t))}return this}scale(t){if(t!==1){let e=this.times;for(let n=0,s=e.length;n!==s;++n)e[n]*=t;$r(this.settings)&&(Hl(this.settings.inTangents,t),Hl(this.settings.outTangents,t))}return this}trim(t,e){let n=this.times,s=n.length,r=0,a=s-1;for(;r!==s&&n[r]<t;)++r;for(;a!==-1&&n[a]>e;)--a;if(++a,r!==0||a!==s){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(Jt("KeyframeTrack: Invalid value size in track.",this),t=!1);let n=this.times,s=this.values,r=n.length;r===0&&(Jt("KeyframeTrack: Track is empty.",this),t=!1);let a=null;for(let o=0;o!==r;o++){let c=n[o];if(typeof c=="number"&&isNaN(c)){Jt("KeyframeTrack: Time is not a valid number.",this,o,c),t=!1;break}if(a!==null&&a>c){Jt("KeyframeTrack: Out of order keys.",this,o,c,a),t=!1;break}a=c}if(s!==void 0&&Du(s))for(let o=0,c=s.length;o!==c;++o){let l=s[o];if(isNaN(l)){Jt("KeyframeTrack: Value is not a valid number.",this,o,l),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===ta,r=t.length-1,a=1;for(let o=1;o<r;++o){let c=!1,l=t[o],h=t[o+1];if(l!==h&&(o!==1||l!==t[0]))if(s)c=!0;else{let p=o*n,u=p-n,m=p+n;for(let g=0;g!==n;++g){let x=e[p+g];if(x!==e[u+g]||x!==e[m+g]){c=!0;break}}}if(c){if(o!==a){t[a]=t[o];let p=o*n,u=a*n;for(let m=0;m!==n;++m)e[u+m]=e[p+m]}++a}}if(r>0){t[a]=t[r];for(let o=r*n,c=a*n,l=0;l!==n;++l)e[c+l]=e[o+l];++a}return a!==t.length?(this.times=t.slice(0,a),this.values=e.slice(0,a*n)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),n=this.constructor,s=new n(this.name,t,e);return s.createInterpolant=this.createInterpolant,$r(this.settings)&&(s.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),s}};function Vl(i,t){for(let e=0,n=i.length;e!==n;e+=2)i[e]+=t}function Hl(i,t){for(let e=0,n=i.length;e!==n;e+=2)i[e]*=t}_n.prototype.ValueTypeName="";_n.prototype.TimeBufferType=Float32Array;_n.prototype.ValueBufferType=Float32Array;_n.prototype.DefaultInterpolation=ha;var Ti=class extends _n{constructor(t,e,n){super(t,e,n)}};Ti.prototype.ValueTypeName="bool";Ti.prototype.ValueBufferType=Array;Ti.prototype.DefaultInterpolation=Os;Ti.prototype.InterpolantFactoryMethodLinear=void 0;Ti.prototype.InterpolantFactoryMethodSmooth=void 0;var wa=class extends _n{constructor(t,e,n,s){super(t,e,n,s)}};wa.prototype.ValueTypeName="color";var Aa=class extends _n{constructor(t,e,n,s){super(t,e,n,s)}};Aa.prototype.ValueTypeName="number";var Ea=class extends Si{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=(n-e)/(s-e),l=t*o;for(let h=l+o;l!==h;l+=4)Be.slerpFlat(r,0,a,l-o,a,l,c);return r}},$s=class extends _n{constructor(t,e,n,s){super(t,e,n,s)}InterpolantFactoryMethodLinear(t){return new Ea(this.times,this.values,this.getValueSize(),t)}};$s.prototype.ValueTypeName="quaternion";$s.prototype.InterpolantFactoryMethodSmooth=void 0;var wi=class extends _n{constructor(t,e,n){super(t,e,n)}};wi.prototype.ValueTypeName="string";wi.prototype.ValueBufferType=Array;wi.prototype.DefaultInterpolation=Os;wi.prototype.InterpolantFactoryMethodLinear=void 0;wi.prototype.InterpolantFactoryMethodSmooth=void 0;var Ca=class extends _n{constructor(t,e,n,s){super(t,e,n,s)}};Ca.prototype.ValueTypeName="vector";var Ra=class{constructor(t,e,n){let s=this,r=!1,a=0,o=0,c,l=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=n,this._abortController=null,this.itemStart=function(h){o++,r===!1&&s.onStart!==void 0&&s.onStart(h,a,o),r=!0},this.itemEnd=function(h){a++,s.onProgress!==void 0&&s.onProgress(h,a,o),a===o&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(h){s.onError!==void 0&&s.onError(h)},this.resolveURL=function(h){return h=h.normalize("NFC"),c?c(h):h},this.setURLModifier=function(h){return c=h,this},this.addHandler=function(h,p){return l.push(h,p),this},this.removeHandler=function(h){let p=l.indexOf(h);return p!==-1&&l.splice(p,2),this},this.getHandler=function(h){for(let p=0,u=l.length;p<u;p+=2){let m=l[p],g=l[p+1];if(m.global&&(m.lastIndex=0),m.test(h))return g}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},Nh=new Ra,Ia=class{constructor(t){this.manager=t!==void 0?t:Nh,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(t,e){let n=this;return new Promise(function(s,r){n.load(t,s,e,r)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}setPriority(t){return this.priority=t,this}setCache(t){return this.cache=t,this}abort(){return this}};Ia.DEFAULT_MATERIAL_NAME="__DEFAULT";var Ks=class extends ln{static registerNode(t){this.prototype._lightNode=t}constructor(t,e=1){super(),this.isLight=!0,this.type="Light",this.color=new ne(t),this.intensity=e}copy(t,e){return super.copy(t,e),this.color.copy(t.color),this.intensity=t.intensity,this}toJSON(t){let e=super.toJSON(t);return e.object.color=this.color.getHex(),e.object.intensity=this.intensity,e}},Qs=class extends Ks{constructor(t,e,n){super(t,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(ln.DEFAULT_UP),this.updateMatrix(),this.groundColor=new ne(e)}copy(t,e){return super.copy(t,e),this.groundColor.copy(t.groundColor),this}toJSON(t){let e=super.toJSON(t);return e.object.groundColor=this.groundColor.getHex(),e}},rc=new Ce,Wl=new J,ql=new J,Pa=class{constructor(t){this.camera=t,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new he(512,512),this.mapType=un,this.map=null,this.mapPass=null,this.matrix=new Ce,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new bi,this._frameExtents=new he(1,1),this._viewportCount=1,this._viewports=[new Re(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(t){let e=this.camera;Wl.setFromMatrixPosition(t.matrixWorld),e.position.copy(Wl),ql.setFromMatrixPosition(t.target.matrixWorld),e.lookAt(ql),e.updateMatrixWorld(),this._updateMatrix(e,this.matrix,this._frustum)}_updateMatrix(t,e,n,s){rc.multiplyMatrices(t.projectionMatrix,t.matrixWorldInverse),n.setFromProjectionMatrix(rc,t.coordinateSystem,t.reversedDepth);let r=this._frameExtents,a=s?s.z/r.x:1,o=s?s.w/r.y:1,c=s?s.x/r.x:0,l=s?s.y/r.y:0;t.coordinateSystem===us||t.reversedDepth?e.set(.5*a,0,0,.5*a+c,0,.5*o,0,.5*o+l,0,0,1,0,0,0,0,1):e.set(.5*a,0,0,.5*a+c,0,.5*o,0,.5*o+l,0,0,.5,.5,0,0,0,1),e.multiply(rc)}getViewport(t){return this._viewports[t]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(t){return this.camera=t.camera.clone(),this.intensity=t.intensity,this.bias=t.bias,this.radius=t.radius,this.autoUpdate=t.autoUpdate,this.needsUpdate=t.needsUpdate,this.normalBias=t.normalBias,this.blurSamples=t.blurSamples,this.mapSize.copy(t.mapSize),this.mapType=t.mapType,this.biasNode=t.biasNode,this.filterNode=t.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let t={};return t.intensity=this.intensity,t.bias=this.bias,t.normalBias=this.normalBias,t.radius=this.radius,t.autoUpdate=this.autoUpdate,t.blurSamples=this.blurSamples,t.mapSize=this.mapSize.toArray(),t.mapType=this.mapType,t.camera=this.camera.toJSON(!1).object,delete t.camera.matrix,t}},Kr=new J,Qr=new Be,qn=new J,js=class extends ln{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Ce,this.projectionMatrix=new Ce,this.projectionMatrixInverse=new Ce,this.coordinateSystem=Sn,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorld.decompose(Kr,Qr,qn),qn.x===1&&qn.y===1&&qn.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Kr,Qr,qn.set(1,1,1)).invert()}updateWorldMatrix(t,e,n=!1){let s=super.updateWorldMatrix(t,e,n);return this.matrixWorld.decompose(Kr,Qr,qn),qn.x===1&&qn.y===1&&qn.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Kr,Qr,qn.set(1,1,1)).invert(),s}clone(){return new this.constructor().copy(this)}},_i=new J,Xl=new he,Yl=new he,sn=class extends js{constructor(t=50,e=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=ua*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(Fo*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return ua*2*Math.atan(Math.tan(Fo*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(t,e,n){_i.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),e.set(_i.x,_i.y).multiplyScalar(-t/_i.z),_i.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(_i.x,_i.y).multiplyScalar(-t/_i.z)}getViewSize(t,e){return this.getViewBounds(t,Xl,Yl),e.subVectors(Yl,Xl)}setViewOffset(t,e,n,s,r,a){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(Fo*.5*this.fov)/this.zoom,n=2*e,s=this.aspect*n,r=-.5*s,a=this.view;if(this.view!==null&&this.view.enabled){let c=a.fullWidth,l=a.fullHeight;r+=a.offsetX*s/c,e-=a.offsetY*n/l,s*=a.width/c,n*=a.height/l}let o=this.filmOffset;o!==0&&(r+=t*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,e,e-n,t,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}};var tr=class extends js{constructor(t=-1,e=1,n=1,s=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=n,this.bottom=s,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,n,s,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-t,a=n+t,o=s+e,c=s-e;if(this.view!==null&&this.view.enabled){let l=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=l*this.view.offsetX,a=r+l*this.view.width,o-=h*this.view.offsetY,c=o-h*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,c,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}},hc=class extends Pa{constructor(){super(new tr(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},zi=class extends Ks{constructor(t,e){super(t,e),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(ln.DEFAULT_UP),this.updateMatrix(),this.target=new ln,this.shadow=new hc}dispose(){super.dispose(),this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}toJSON(t){let e=super.toJSON(t);return e.object.shadow=this.shadow.toJSON(),e.object.target=this.target.uuid,e}};var os=-90,cs=1,xs=class extends ln{constructor(t,e,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new sn(os,cs,t,e);s.layers=this.layers,this.add(s);let r=new sn(os,cs,t,e);r.layers=this.layers,this.add(r);let a=new sn(os,cs,t,e);a.layers=this.layers,this.add(a);let o=new sn(os,cs,t,e);o.layers=this.layers,this.add(o);let c=new sn(os,cs,t,e);c.layers=this.layers,this.add(c);let l=new sn(os,cs,t,e);l.layers=this.layers,this.add(l)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[n,s,r,a,o,c]=e;for(let l of e)this.remove(l);if(t===Sn)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(t===us)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let l of e)this.add(l),l.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,c,l,h]=this.children,p=t.getRenderTarget(),u=t.getActiveCubeFace(),m=t.getActiveMipmapLevel(),g=t.xr.enabled;t.xr.enabled=!1;let x=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let d=!1;t.isWebGLRenderer===!0?d=t.state.buffers.depth.getReversed():d=t.reversedDepthBuffer,t.setRenderTarget(n,0,s),d&&t.autoClear===!1&&t.clearDepth(),t.render(e,r),t.setRenderTarget(n,1,s),d&&t.autoClear===!1&&t.clearDepth(),t.render(e,a),t.setRenderTarget(n,2,s),d&&t.autoClear===!1&&t.clearDepth(),t.render(e,o),t.setRenderTarget(n,3,s),d&&t.autoClear===!1&&t.clearDepth(),t.render(e,c),t.setRenderTarget(n,4,s),d&&t.autoClear===!1&&t.clearDepth(),t.render(e,l),n.texture.mipmapsAutoUpdate=x,t.setRenderTarget(n,5,s),d&&t.autoClear===!1&&t.clearDepth(),t.render(e,h),t.setRenderTarget(p,u,m),t.xr.enabled=g,n.texture.needsPMREMUpdate=!0}},La=class extends sn{constructor(t=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=t,this.perCameraFrustumCulled=!1}};var Vc="\\[\\]\\.:\\/",cf=new RegExp("["+Vc+"]","g"),Hc="[^"+Vc+"]",lf="[^"+Vc.replace("\\.","")+"]",hf=/((?:WC+[\/:])*)/.source.replace("WC",Hc),uf=/(WCOD+)?/.source.replace("WCOD",lf),ff=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Hc),df=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Hc),pf=new RegExp("^"+hf+uf+ff+df+"$"),mf=["material","materials","bones","map"],jr=["__proto__","constructor","prototype"],uc=class{constructor(t,e,n){let s=n||De.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,s)}getValue(t,e){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(t,e)}setValue(t,e){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].unbind()}},De=class i{constructor(t,e,n){this.path=e,this.parsedPath=n||i.parseTrackName(e),this.node=i.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,n){return t&&t.isAnimationObjectGroup?new i.Composite(t,e,n):new i(t,e,n)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(cf,"")}static parseTrackName(t){let e=pf.exec(t);if(e===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+t);let n={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);mf.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+t);return n}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let n=t.skeleton.getBoneByName(e);if(n!==void 0)return n}if(t.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===e||o.uuid===e)return o;let c=n(o.children);if(c)return c}return null},s=n(t.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)t[e++]=n[s]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,n=e.objectName,s=e.propertyName,r=e.propertyIndex;if(t||(t=i.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){Qt("PropertyBinding: No target node found for track: "+this.path+".");return}if(jr.includes(n)||jr.includes(e.objectIndex)||jr.includes(s)||jr.includes(r)){Jt("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let l=e.objectIndex;switch(n){case"materials":if(!t.material){Jt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){Jt("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){Jt("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let h=0;h<t.length;h++)if(t[h].name===l){l=h;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){Jt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){Jt("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[n]===void 0){Jt("PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[n]}if(l!==void 0){if(t[l]===void 0){Jt("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[l]}}let a=t[s];if(a===void 0){let l=e.nodeName;Jt("PropertyBinding: Trying to update property for track: "+l+"."+s+" but it wasn't found.",t);return}let o=this.Versioning.None;this.targetObject=t,t.isMaterial===!0?o=this.Versioning.NeedsUpdate:t.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!t.geometry){Jt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){Jt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[r]!==void 0&&(r=t.morphTargetDictionary[r])}if(a[r]===void 0){Jt("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",t);return}c=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(c=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=s;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};De.Composite=uc;De.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};De.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};De.prototype.GetterByBindingType=[De.prototype._getValue_direct,De.prototype._getValue_array,De.prototype._getValue_arrayElement,De.prototype._getValue_toArray];De.prototype.SetterByBindingTypeAndVersioning=[[De.prototype._setValue_direct,De.prototype._setValue_direct_setNeedsUpdate,De.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[De.prototype._setValue_array,De.prototype._setValue_array_setNeedsUpdate,De.prototype._setValue_array_setMatrixWorldNeedsUpdate],[De.prototype._setValue_arrayElement,De.prototype._setValue_arrayElement_setNeedsUpdate,De.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[De.prototype._setValue_fromArray,De.prototype._setValue_fromArray_setNeedsUpdate,De.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var yg=new Float32Array(1);var fc=class{static{this.prototype.isMatrix2=!0}constructor(t,e,n,s){this.elements=[1,0,0,1],t!==void 0&&this.set(t,e,n,s)}identity(){return this.set(1,0,0,1),this}fromArray(t,e=0){for(let n=0;n<4;n++)this.elements[n]=t[n+e];return this}set(t,e,n,s){let r=this.elements;return r[0]=t,r[2]=e,r[1]=n,r[3]=s,this}};function Wc(i,t,e,n){let s=gf(n);switch(e){case Lc:return i*t;case Nc:return i*t/s.components*s.byteLength;case Oa:return i*t/s.components*s.byteLength;case Ei:return i*t*2/s.components*s.byteLength;case Ba:return i*t*2/s.components*s.byteLength;case Dc:return i*t*3/s.components*s.byteLength;case Gn:return i*t*4/s.components*s.byteLength;case za:return i*t*4/s.components*s.byteLength;case sr:case rr:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*8;case ar:case or:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case ka:case Ha:return Math.max(i,16)*Math.max(t,8)/4;case Ga:case Va:return Math.max(i,8)*Math.max(t,8)/2;case Wa:case qa:case Ya:case Za:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*8;case Xa:case cr:case Ja:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case $a:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case Ka:return Math.floor((i+4)/5)*Math.floor((t+3)/4)*16;case Qa:return Math.floor((i+4)/5)*Math.floor((t+4)/5)*16;case ja:return Math.floor((i+5)/6)*Math.floor((t+4)/5)*16;case to:return Math.floor((i+5)/6)*Math.floor((t+5)/6)*16;case eo:return Math.floor((i+7)/8)*Math.floor((t+4)/5)*16;case no:return Math.floor((i+7)/8)*Math.floor((t+5)/6)*16;case io:return Math.floor((i+7)/8)*Math.floor((t+7)/8)*16;case so:return Math.floor((i+9)/10)*Math.floor((t+4)/5)*16;case ro:return Math.floor((i+9)/10)*Math.floor((t+5)/6)*16;case ao:return Math.floor((i+9)/10)*Math.floor((t+7)/8)*16;case oo:return Math.floor((i+9)/10)*Math.floor((t+9)/10)*16;case co:return Math.floor((i+11)/12)*Math.floor((t+9)/10)*16;case lo:return Math.floor((i+11)/12)*Math.floor((t+11)/12)*16;case ho:case uo:case fo:return Math.ceil(i/4)*Math.ceil(t/4)*16;case po:case mo:return Math.ceil(i/4)*Math.ceil(t/4)*8;case lr:case go:return Math.ceil(i/4)*Math.ceil(t/4)*16}throw new Error(`Unable to determine texture byte length for ${e} format.`)}function gf(i){switch(i){case un:case Cc:return{byteLength:1,components:1};case ys:case Rc:case zn:return{byteLength:2,components:1};case Ua:case Fa:return{byteLength:2,components:4};case Bn:case Na:case An:return{byteLength:4,components:1};case Ic:case Pc:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Qt("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");/**
 * @license
 * Copyright 2010-2026 Three.js Authors
 * SPDX-License-Identifier: MIT
 */function nu(){let i=null,t=!1,e=null,n=null;function s(r,a){n=i.requestAnimationFrame(s),e(r,a)}return{start:function(){t!==!0&&e!==null&&i!==null&&(n=i.requestAnimationFrame(s),t=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(n),t=!1},setAnimationLoop:function(r){e=r},setContext:function(r){i=r}}}function xf(i){let t=new WeakMap;function e(c,l){let h=c.array,p=c.usage,u=h.byteLength,m=i.createBuffer();i.bindBuffer(l,m),i.bufferData(l,h,p),c.onUploadCallback();let g;if(h instanceof Float32Array)g=i.FLOAT;else if(typeof Float16Array<"u"&&h instanceof Float16Array)g=i.HALF_FLOAT;else if(h instanceof Uint16Array)g=i.UNSIGNED_SHORT;else if(h instanceof Int16Array)g=i.SHORT;else if(h instanceof Uint32Array)g=i.UNSIGNED_INT;else if(h instanceof Int32Array)g=i.INT;else if(h instanceof Int8Array)g=i.BYTE;else if(h instanceof Uint8Array)g=i.UNSIGNED_BYTE;else if(h instanceof Uint8ClampedArray)g=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+h);return{buffer:m,type:g,bytesPerElement:h.BYTES_PER_ELEMENT,version:c.version,size:u}}function n(c,l,h){let p=l.array,u=l.updateRanges;if(i.bindBuffer(h,c),u.length===0)i.bufferSubData(h,0,p);else{u.sort(s);let m=0;for(let g=1;g<u.length;g++){let x=u[m],d=u[g];d.start<=x.start+x.count+1?x.count=Math.max(x.count,d.start+d.count-x.start):(++m,u[m]=d)}u.length=m+1;for(let g=0,x=u.length;g<x;g++){let d=u[g];i.bufferSubData(h,d.start*p.BYTES_PER_ELEMENT,p,d.start,d.count)}l.clearUpdateRanges()}l.onUploadCallback()}function s(c,l){return c.start-l.start}function r(c){return c.isInterleavedBufferAttribute&&(c=c.data),t.get(c)}function a(c){c.isInterleavedBufferAttribute&&(c=c.data);let l=t.get(c);l&&(i.deleteBuffer(l.buffer),t.delete(c))}function o(c,l){if(c.isInterleavedBufferAttribute&&(c=c.data),c.isGLBufferAttribute){let p=t.get(c);(!p||p.version<c.version)&&t.set(c,{buffer:c.buffer,type:c.type,bytesPerElement:c.elementSize,version:c.version});return}let h=t.get(c);if(h===void 0)t.set(c,e(c,l));else if(h.version<c.version){if(h.size!==c.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(h.buffer,c,l),h.version=c.version}}return{get:r,remove:a,update:o}}var vf=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,Mf=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,yf=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,bf=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Sf=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,Tf=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,wf=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,Af=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,Ef=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,Cf=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,Rf=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,If=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,Pf=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,Lf=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,Df=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,Nf=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,Uf=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,Ff=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,Of=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,Bf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,zf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,Gf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,kf=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,Vf=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,Hf=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,Wf=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,qf=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,Xf=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,Yf=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,Zf="gl_FragColor = linearToOutputTexel( gl_FragColor );",Jf=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,$f=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,Kf=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,Qf=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,jf=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,td=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,ed=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,nd=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,id=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,sd=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,rd=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,ad=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,od=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,cd=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,ld=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,hd=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,ud=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,fd=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,dd=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,pd=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,md=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,gd=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,_d=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,xd=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,vd=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Md=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,yd=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,bd=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Sd=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Td=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,wd=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Ad=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Ed=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,Cd=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Rd=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Id=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Pd=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,Ld=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,Dd=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Nd=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,Ud=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Fd=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,Od=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,Bd=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,zd=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Gd=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,kd=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,Vd=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,Hd=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,Wd=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,qd=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,Xd=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,Yd=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,Zd=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,Jd=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,$d=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,Kd=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,Qd=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,jd=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,tp=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,ep=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,np=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,ip=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,sp=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,rp=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,ap=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,op=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,cp=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,lp=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,hp=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,up=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,fp=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,dp=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,pp=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,mp=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,gp=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,_p=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,xp=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,vp=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Mp=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,yp=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,bp=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Sp=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Tp=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,wp=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,Ap=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Ep=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,Cp=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Rp=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Ip=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Pp=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Lp=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,Dp=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Np=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Up=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Fp=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,Op=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Bp=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,zp=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,Gp=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,kp=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Vp=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,Hp=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Wp=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,qp=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Xp=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,Yp=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,Zp=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Jp=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,$p=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Kp=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,ce={alphahash_fragment:vf,alphahash_pars_fragment:Mf,alphamap_fragment:yf,alphamap_pars_fragment:bf,alphatest_fragment:Sf,alphatest_pars_fragment:Tf,aomap_fragment:wf,aomap_pars_fragment:Af,batching_pars_vertex:Ef,batching_vertex:Cf,begin_vertex:Rf,beginnormal_vertex:If,bsdfs:Pf,iridescence_fragment:Lf,bumpmap_pars_fragment:Df,clipping_planes_fragment:Nf,clipping_planes_pars_fragment:Uf,clipping_planes_pars_vertex:Ff,clipping_planes_vertex:Of,color_fragment:Bf,color_pars_fragment:zf,color_pars_vertex:Gf,color_vertex:kf,common:Vf,defaultnormal_vertex:Hf,displacementmap_pars_vertex:Wf,displacementmap_vertex:qf,emissivemap_fragment:Xf,emissivemap_pars_fragment:Yf,colorspace_fragment:Zf,colorspace_pars_fragment:Jf,envmap_fragment:$f,envmap_common_pars_fragment:Kf,envmap_pars_fragment:Qf,envmap_pars_vertex:jf,envmap_physical_pars_fragment:hd,envmap_vertex:td,fog_vertex:ed,fog_pars_vertex:nd,fog_fragment:id,fog_pars_fragment:sd,gradientmap_pars_fragment:rd,lightmap_pars_fragment:ad,lights_lambert_fragment:od,lights_lambert_pars_fragment:cd,lights_pars_begin:ld,lights_toon_fragment:ud,lights_toon_pars_fragment:fd,lights_phong_fragment:dd,lights_phong_pars_fragment:pd,lights_physical_fragment:md,lights_physical_pars_fragment:gd,lights_fragment_begin:_d,lights_fragment_maps:xd,lights_fragment_end:vd,lightprobes_pars_fragment:Md,logdepthbuf_fragment:yd,logdepthbuf_pars_fragment:bd,logdepthbuf_pars_vertex:Sd,logdepthbuf_vertex:Td,map_fragment:wd,map_pars_fragment:Ad,map_particle_fragment:Ed,map_particle_pars_fragment:Cd,metalnessmap_fragment:Rd,metalnessmap_pars_fragment:Id,morphinstance_vertex:Pd,morphcolor_vertex:Ld,morphnormal_vertex:Dd,morphtarget_pars_vertex:Nd,morphtarget_vertex:Ud,normal_fragment_begin:Fd,normal_fragment_maps:Od,normal_pars_fragment:Bd,normal_pars_vertex:zd,normal_vertex:Gd,normalmap_pars_fragment:kd,clearcoat_normal_fragment_begin:Vd,clearcoat_normal_fragment_maps:Hd,clearcoat_pars_fragment:Wd,iridescence_pars_fragment:qd,opaque_fragment:Xd,packing:Yd,premultiplied_alpha_fragment:Zd,project_vertex:Jd,dithering_fragment:$d,dithering_pars_fragment:Kd,roughnessmap_fragment:Qd,roughnessmap_pars_fragment:jd,shadowmap_pars_fragment:tp,shadowmap_pars_vertex:ep,shadowmap_vertex:np,shadowmask_pars_fragment:ip,skinbase_vertex:sp,skinning_pars_vertex:rp,skinning_vertex:ap,skinnormal_vertex:op,specularmap_fragment:cp,specularmap_pars_fragment:lp,tonemapping_fragment:hp,tonemapping_pars_fragment:up,transmission_fragment:fp,transmission_pars_fragment:dp,uv_pars_fragment:pp,uv_pars_vertex:mp,uv_vertex:gp,worldpos_vertex:_p,background_vert:xp,background_frag:vp,backgroundCube_vert:Mp,backgroundCube_frag:yp,cube_vert:bp,cube_frag:Sp,depth_vert:Tp,depth_frag:wp,distance_vert:Ap,distance_frag:Ep,equirect_vert:Cp,equirect_frag:Rp,linedashed_vert:Ip,linedashed_frag:Pp,meshbasic_vert:Lp,meshbasic_frag:Dp,meshlambert_vert:Np,meshlambert_frag:Up,meshmatcap_vert:Fp,meshmatcap_frag:Op,meshnormal_vert:Bp,meshnormal_frag:zp,meshphong_vert:Gp,meshphong_frag:kp,meshphysical_vert:Vp,meshphysical_frag:Hp,meshtoon_vert:Wp,meshtoon_frag:qp,points_vert:Xp,points_frag:Yp,shadow_vert:Zp,shadow_frag:Jp,sprite_vert:$p,sprite_frag:Kp},dr=class extends gn{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let n={width:t,height:t,depth:1},s=[n,n,n,n,n,n];this.texture=new Xs(s),this._setTextureOptions(e),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},s=new gs(5,5,5),r=new Zn({name:"CubemapFromEquirect",uniforms:Wi(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:Je,blending:ki});r.uniforms.tEquirect.value=e;let a=new jt(s,r),o=e.minFilter;return e.minFilter===li&&(e.minFilter=Ve),new xs(1,10,this).update(t,a),e.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(t,e=!0,n=!0,s=!0){let r=t.getRenderTarget();for(let a=0;a<6;a++)t.setRenderTarget(this,a),t.clear(e,n,s);t.setRenderTarget(r)}},yo=class{constructor(t,e){this._renderer=t,this._name=e,this._cubeCamera=new xs(1,10,null),this._boxMesh=new jt(new gs(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(t,e){let n;return t.mapping===ci||t.mapping===Ai?(this._cubemapMaterial===null&&(this._cubemapMaterial=Fh(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=Uh(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=t,this.render(e,0,n),e}render(t,e,n){let s=this._boxMesh,r=this._cubeCamera;s.material=n,r.renderTarget=t,r.activeMipmapLevel=e;let a=t.width>>e;t.viewport.set(0,0,a,a),r.update(this._renderer,s),t.viewport.set(0,0,t.width,t.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=Fh(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Uh(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(t){this._boxMesh.material=t,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function bo(i,t,e){return new dr(i,{minFilter:li,generateMipmaps:t,type:zn,colorSpace:Fn,depthBuffer:e})}function Ss(i,t,e){return new Zn({name:i,uniforms:t,vertexShader:ce.cube_vert,fragmentShader:e,side:Je,blending:ki,depthTest:!1,depthWrite:!1})}function Uh(i){return Ss(i+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function Fh(i){return Ss(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var Qp=256,Oh=256,jp=512,Yc=class{constructor(t){this._cubeMapGenerator=new yo(t,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(t,e,n=null){let s=e*9-1,r=(s<0?Math.max(s+1,0):Math.pow(2,s))/64,a=Math.min(Math.max(xo(6/r),16),Qp),o=Math.min(2*a,Oh),c=2/o,l=2/a,h=Math.max(Math.sqrt(Math.max(r*r-l*l/3-c*c/6,0)),.25*l);n!==null&&n.width!==a&&(n.dispose(),n=null),n===null&&(n=bo(a,!1,!1),n.texture.minFilter=Ve);let p=this._getSourceTarget(t);this._blurMaterial===null&&(this._blurMaterial=tm());let u=this._blurMaterial.uniforms;return u.envMap.value=p.texture,u.falloff.value=-.5/(h*h),u.level.value=Math.log2(p.width/o),u.sourceSize.value=o,u.radius.value=a>16?Math.ceil(4*h/c):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(t){let e=t.image,s=t.mapping===ci||t.mapping===Ai?e[0].width||e[0].image.width:e.width/8,r=Math.min(Math.max(xo(s),Oh),jp);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=bo(r,!0,!1)),this._cubeMapGenerator.fromTexture(t,this._sourceTarget),this._sourceTarget}};function tm(){return Ss("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var Pt={common:{diffuse:{value:new ne(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new te},alphaMap:{value:null},alphaMapTransform:{value:new te},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new te}},envmap:{envMap:{value:null},envMapRotation:{value:new te},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new te}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new te}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new te},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new te},normalScale:{value:new he(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new te},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new te}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new te}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new te}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new ne(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new ne(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new te},alphaTest:{value:0},uvTransform:{value:new te}},sprite:{diffuse:{value:new ne(16777215)},opacity:{value:1},center:{value:new he(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new te},alphaMap:{value:null},alphaMapTransform:{value:new te},alphaTest:{value:0}}},Qn={basic:{uniforms:tn([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.fog]),vertexShader:ce.meshbasic_vert,fragmentShader:ce.meshbasic_frag},lambert:{uniforms:tn([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,Pt.lights,{emissive:{value:new ne(0)},envMapIntensity:{value:1}}]),vertexShader:ce.meshlambert_vert,fragmentShader:ce.meshlambert_frag},phong:{uniforms:tn([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,Pt.lights,{emissive:{value:new ne(0)},specular:{value:new ne(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:ce.meshphong_vert,fragmentShader:ce.meshphong_frag},standard:{uniforms:tn([Pt.common,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.roughnessmap,Pt.metalnessmap,Pt.fog,Pt.lights,{emissive:{value:new ne(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:ce.meshphysical_vert,fragmentShader:ce.meshphysical_frag},toon:{uniforms:tn([Pt.common,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.gradientmap,Pt.fog,Pt.lights,{emissive:{value:new ne(0)}}]),vertexShader:ce.meshtoon_vert,fragmentShader:ce.meshtoon_frag},matcap:{uniforms:tn([Pt.common,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,{matcap:{value:null}}]),vertexShader:ce.meshmatcap_vert,fragmentShader:ce.meshmatcap_frag},points:{uniforms:tn([Pt.points,Pt.fog]),vertexShader:ce.points_vert,fragmentShader:ce.points_frag},dashed:{uniforms:tn([Pt.common,Pt.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:ce.linedashed_vert,fragmentShader:ce.linedashed_frag},depth:{uniforms:tn([Pt.common,Pt.displacementmap]),vertexShader:ce.depth_vert,fragmentShader:ce.depth_frag},normal:{uniforms:tn([Pt.common,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,{opacity:{value:1}}]),vertexShader:ce.meshnormal_vert,fragmentShader:ce.meshnormal_frag},sprite:{uniforms:tn([Pt.sprite,Pt.fog]),vertexShader:ce.sprite_vert,fragmentShader:ce.sprite_frag},background:{uniforms:{uvTransform:{value:new te},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:ce.background_vert,fragmentShader:ce.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new te}},vertexShader:ce.backgroundCube_vert,fragmentShader:ce.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:ce.cube_vert,fragmentShader:ce.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:ce.equirect_vert,fragmentShader:ce.equirect_frag},distance:{uniforms:tn([Pt.common,Pt.displacementmap,{referencePosition:{value:new J},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:ce.distance_vert,fragmentShader:ce.distance_frag},shadow:{uniforms:tn([Pt.lights,Pt.fog,{color:{value:new ne(0)},opacity:{value:1}}]),vertexShader:ce.shadow_vert,fragmentShader:ce.shadow_frag}};Qn.physical={uniforms:tn([Qn.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new te},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new te},clearcoatNormalScale:{value:new he(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new te},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new te},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new te},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new te},sheen:{value:0},sheenColor:{value:new ne(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new te},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new te},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new te},transmissionSamplerSize:{value:new he},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new te},attenuationDistance:{value:0},attenuationColor:{value:new ne(0)},specularColor:{value:new ne(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new te},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new te},anisotropyVector:{value:new he},anisotropyMap:{value:null},anisotropyMapTransform:{value:new te}}]),vertexShader:ce.meshphysical_vert,fragmentShader:ce.meshphysical_frag};var vo={r:0,b:0,g:0},em=new Ce,iu=new te;iu.set(-1,0,0,0,1,0,0,0,1);function nm(i,t,e,n,s,r){let a=new ne(0),o=s===!0?0:1,c,l,h=null,p=0,u=null,m=new WeakMap,g=null;function x(I){let S=I.isScene===!0?I.background:null;if(S&&S.isTexture){let _=S.mapping;(_===ci||_===Ai||_===nr||_===ir)&&I.backgroundBlurriness>0&&S.isPMREMTexture===!1?S=d(I):S=t.get(S)}return S}function d(I){let S=I.background,_=m.get(I);_===void 0&&(_={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){_.texture.removeEventListener("dispose",_.onTextureDispose),_.texture=null,_.renderTarget.dispose(),_.renderTarget=null}},m.set(I,_));let E=I.backgroundBlurriness;if(_.texture!==S||_.version!==S.pmremVersion||_.blurriness!==E){let H=S.image;if(!(H&&(S.isCubeTexture===!0?H.length===6&&H.includes(void 0)===!1:H.height>0)))return null;g===null&&(g=new Yc(i)),_.renderTarget=g.fromTexture(S,E,_.renderTarget),_.texture!==S&&(_.texture!==null&&_.texture.removeEventListener("dispose",_.onTextureDispose),S.addEventListener("dispose",_.onTextureDispose),_.texture=S),_.version=S.pmremVersion,_.blurriness=E}return _.renderTarget.texture}function f(I){let S=!1,_=x(I);_===null?A(a,o):_&&_.isColor&&(A(_,1),S=!0);let E=i.xr.getEnvironmentBlendMode();E==="additive"?e.buffers.color.setClear(0,0,0,1,r):E==="alpha-blend"&&e.buffers.color.setClear(0,0,0,0,r),(i.autoClear||S)&&(e.buffers.depth.setTest(!0),e.buffers.depth.setMask(!0),e.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function M(I,S){let _=x(S);_&&_.isCubeTexture?(l===void 0&&(l=new jt(new gs(1,1,1),new Zn({name:"BackgroundCubeMaterial",uniforms:Wi(Qn.backgroundCube.uniforms),vertexShader:Qn.backgroundCube.vertexShader,fragmentShader:Qn.backgroundCube.fragmentShader,side:Je,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),l.geometry.deleteAttribute("uv"),l.onBeforeRender=function(E,H,O){this.matrixWorld.copyPosition(O.matrixWorld)},Object.defineProperty(l.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(l)),l.material.uniforms.envMap.value=_,l.material.uniforms.backgroundBlurriness.value=S.backgroundBlurriness,l.material.uniforms.backgroundIntensity.value=S.backgroundIntensity,l.material.uniforms.backgroundRotation.value.setFromMatrix4(em.makeRotationFromEuler(S.backgroundRotation)).transpose(),_.isRenderTargetTexture===!1&&l.material.uniforms.backgroundRotation.value.premultiply(iu),l.material.toneMapped=xe.getTransfer(_.colorSpace)!==we,(h!==_||p!==_.version||u!==i.toneMapping)&&(l.material.needsUpdate=!0,h=_,p=_.version,u=i.toneMapping),l.layers.enableAll(),I.unshift(l,l.geometry,l.material,0,0,null)):_&&_.isTexture&&(c===void 0&&(c=new jt(new Js(2,2),new Zn({name:"BackgroundMaterial",uniforms:Wi(Qn.background.uniforms),vertexShader:Qn.background.vertexShader,fragmentShader:Qn.background.fragmentShader,side:On,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(c)),c.material.uniforms.t2D.value=_,c.material.uniforms.backgroundIntensity.value=S.backgroundIntensity,c.material.toneMapped=xe.getTransfer(_.colorSpace)!==we,_.matrixAutoUpdate===!0&&_.updateMatrix(),c.material.uniforms.uvTransform.value.copy(_.matrix),(h!==_||p!==_.version||u!==i.toneMapping)&&(c.material.needsUpdate=!0,h=_,p=_.version,u=i.toneMapping),c.layers.enableAll(),I.unshift(c,c.geometry,c.material,0,0,null))}function A(I,S){I.getRGB(vo,kc(i)),e.buffers.color.setClear(vo.r,vo.g,vo.b,S,r)}function v(){l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),m=new WeakMap,g!==null&&(g.dispose(),g=null)}return{getClearColor:function(){return a},setClearColor:function(I,S=1){a.set(I),o=S,A(a,o)},getClearAlpha:function(){return o},setClearAlpha:function(I){o=I,A(a,o)},render:f,addToRenderList:M,dispose:v}}function im(i,t){let e=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},s=u(null),r=s,a=!1;function o(U,R,T,w,C){let D=!1,F=p(U,w,T,R);r!==F&&(r=F,l(r.object)),D=m(U,w,T,C),D&&g(U,w,T,C),C!==null&&t.update(C,i.ELEMENT_ARRAY_BUFFER),(D||a)&&(a=!1,v(U,R,T,w),C!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,t.get(C).buffer))}function c(){return i.createVertexArray()}function l(U){return i.bindVertexArray(U)}function h(U){return i.deleteVertexArray(U)}function p(U,R,T,w){let C=w.wireframe===!0,D=n[R.id];D===void 0&&(D={},n[R.id]=D);let F=U.isInstancedMesh===!0?U.id:0,G=D[F];G===void 0&&(G={},D[F]=G);let N=G[T.id];N===void 0&&(N={},G[T.id]=N);let z=N[C];return z===void 0&&(z=u(c()),N[C]=z),z}function u(U){let R=[],T=[],w=[];for(let C=0;C<e;C++)R[C]=0,T[C]=0,w[C]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:R,enabledAttributes:T,attributeDivisors:w,object:U,attributes:{},index:null}}function m(U,R,T,w){let C=r.attributes,D=R.attributes,F=0,G=T.getAttributes();for(let N in G)if(G[N].location>=0){let X=C[N],V=D[N];if(V===void 0&&(N==="instanceMatrix"&&U.instanceMatrix&&(V=U.instanceMatrix),N==="instanceColor"&&U.instanceColor&&(V=U.instanceColor)),X===void 0||X.attribute!==V||V&&X.data!==V.data)return!0;F++}return r.attributesNum!==F||r.index!==w}function g(U,R,T,w){let C={},D=R.attributes,F=0,G=T.getAttributes();for(let N in G)if(G[N].location>=0){let X=D[N];X===void 0&&(N==="instanceMatrix"&&U.instanceMatrix&&(X=U.instanceMatrix),N==="instanceColor"&&U.instanceColor&&(X=U.instanceColor));let V={};V.attribute=X,X&&X.data&&(V.data=X.data),C[N]=V,F++}r.attributes=C,r.attributesNum=F,r.index=w}function x(){let U=r.newAttributes;for(let R=0,T=U.length;R<T;R++)U[R]=0}function d(U){f(U,0)}function f(U,R){let T=r.newAttributes,w=r.enabledAttributes,C=r.attributeDivisors;T[U]=1,w[U]===0&&(i.enableVertexAttribArray(U),w[U]=1),C[U]!==R&&(i.vertexAttribDivisor(U,R),C[U]=R)}function M(){let U=r.newAttributes,R=r.enabledAttributes;for(let T=0,w=R.length;T<w;T++)R[T]!==U[T]&&(i.disableVertexAttribArray(T),R[T]=0)}function A(U,R,T,w,C,D,F){F===!0?i.vertexAttribIPointer(U,R,T,C,D):i.vertexAttribPointer(U,R,T,w,C,D)}function v(U,R,T,w){x();let C=w.attributes,D=T.getAttributes(),F=R.defaultAttributeValues;for(let G in D){let N=D[G];if(N.location>=0){let z=C[G];if(z===void 0&&(G==="instanceMatrix"&&U.instanceMatrix&&(z=U.instanceMatrix),G==="instanceColor"&&U.instanceColor&&(z=U.instanceColor)),z!==void 0){let X=z.normalized,V=z.itemSize,Q=t.get(z);if(Q===void 0)continue;let k=Q.buffer,q=Q.type,et=Q.bytesPerElement,st=q===i.INT||q===i.UNSIGNED_INT||z.gpuType===Na;if(z.isInterleavedBufferAttribute){let nt=z.data,ut=nt.isInterleavedBuffer===!0?nt.stride:nt.itemSize,_t=z.offset;if(nt.isInstancedInterleavedBuffer||nt.isInstancedBufferAttribute){for(let ot=0;ot<N.locationSize;ot++)f(N.location+ot,nt.meshPerAttribute);U.isInstancedMesh!==!0&&w._maxInstanceCount===void 0&&(w._maxInstanceCount=nt.meshPerAttribute*nt.count)}else for(let ot=0;ot<N.locationSize;ot++)d(N.location+ot);i.bindBuffer(i.ARRAY_BUFFER,k);for(let ot=0;ot<N.locationSize;ot++)A(N.location+ot,V/N.locationSize,q,X,ut*et,(_t+V/N.locationSize*ot)*et,st)}else{if(z.isInstancedBufferAttribute){for(let nt=0;nt<N.locationSize;nt++)f(N.location+nt,z.meshPerAttribute);U.isInstancedMesh!==!0&&w._maxInstanceCount===void 0&&(w._maxInstanceCount=z.meshPerAttribute*z.count)}else for(let nt=0;nt<N.locationSize;nt++)d(N.location+nt);i.bindBuffer(i.ARRAY_BUFFER,k);for(let nt=0;nt<N.locationSize;nt++)A(N.location+nt,V/N.locationSize,q,X,V*et,V/N.locationSize*nt*et,st)}}else if(F!==void 0){let X=F[G];if(X!==void 0)switch(X.length){case 2:i.vertexAttrib2fv(N.location,X);break;case 3:i.vertexAttrib3fv(N.location,X);break;case 4:i.vertexAttrib4fv(N.location,X);break;default:i.vertexAttrib1fv(N.location,X)}}}}M()}function I(){H();for(let U in n){let R=n[U];for(let T in R){let w=R[T];for(let C in w){let D=w[C];for(let F in D)h(D[F].object),delete D[F];delete w[C]}}delete n[U]}}function S(U){if(n[U.id]===void 0)return;let R=n[U.id];for(let T in R){let w=R[T];for(let C in w){let D=w[C];for(let F in D)h(D[F].object),delete D[F];delete w[C]}}delete n[U.id]}function _(U){for(let R in n){let T=n[R];for(let w in T){let C=T[w];if(C[U.id]===void 0)continue;let D=C[U.id];for(let F in D)h(D[F].object),delete D[F];delete C[U.id]}}}function E(U){for(let R in n){let T=n[R],w=U.isInstancedMesh===!0?U.id:0,C=T[w];if(C!==void 0){for(let D in C){let F=C[D];for(let G in F)h(F[G].object),delete F[G];delete C[D]}delete T[w],Object.keys(T).length===0&&delete n[R]}}}function H(){O(),a=!0,r!==s&&(r=s,l(r.object))}function O(){s.geometry=null,s.program=null,s.wireframe=!1}return{setup:o,reset:H,resetDefaultState:O,dispose:I,releaseStatesOfGeometry:S,releaseStatesOfObject:E,releaseStatesOfProgram:_,initAttributes:x,enableAttribute:d,disableUnusedAttributes:M}}function sm(i,t,e){let n;function s(c){n=c}function r(c,l){i.drawArrays(n,c,l),e.update(l,n,1)}function a(c,l,h){h!==0&&(i.drawArraysInstanced(n,c,l,h),e.update(l,n,h))}function o(c,l,h){if(h===0)return;t.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,c,0,l,0,h);let u=0;for(let m=0;m<h;m++)u+=l[m];e.update(u,n,1)}this.setMode=s,this.render=r,this.renderInstances=a,this.renderMultiDraw=o}function rm(i,t,e,n){let s;function r(){if(s!==void 0)return s;if(t.has("EXT_texture_filter_anisotropic")===!0){let _=t.get("EXT_texture_filter_anisotropic");s=i.getParameter(_.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else s=0;return s}function a(_){return!(_!==Gn&&n.convert(_)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(_){let E=_===zn&&(t.has("EXT_color_buffer_half_float")||t.has("EXT_color_buffer_float"));return!(_!==un&&_!==An&&!E&&n.convert(_)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function c(_){if(_==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";_="mediump"}return _==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let l=e.precision!==void 0?e.precision:"highp",h=c(l);h!==l&&(Qt("WebGLRenderer:",l,"not supported, using",h,"instead."),l=h);let p=e.reversedDepthBuffer===!0&&t.has("EXT_clip_control"),u=e.logarithmicDepthBuffer===!0&&p===!1;e.reversedDepthBuffer===!0&&p===!1&&Qt("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),e.logarithmicDepthBuffer===!0&&p===!0&&Qt("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let m=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),g=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),x=i.getParameter(i.MAX_TEXTURE_SIZE),d=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),f=i.getParameter(i.MAX_VERTEX_ATTRIBS),M=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),A=i.getParameter(i.MAX_VARYING_VECTORS),v=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),I=i.getParameter(i.MAX_SAMPLES),S=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:c,textureFormatReadable:a,textureTypeReadable:o,precision:l,logarithmicDepthBuffer:u,reversedDepthBuffer:p,maxTextures:m,maxVertexTextures:g,maxTextureSize:x,maxCubemapSize:d,maxAttributes:f,maxVertexUniforms:M,maxVaryings:A,maxFragmentUniforms:v,maxSamples:I,samples:S}}function am(i){let t=this,e=null,n=0,s=!1,r=!1,a=new Un,o=new te,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(p,u){let m=p.length!==0||u||n!==0||s;return s=u,n=p.length,m},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(p,u){e=h(p,u,0)},this.setState=function(p,u,m){let g=p.clippingPlanes,x=p.clipIntersection,d=p.clipShadows,f=i.get(p);if(!s||g===null||g.length===0||r&&!d)r?h(null):l();else{let M=r?0:n,A=M*4,v=f.clippingState||null;c.value=v,v=h(g,u,A,m);for(let I=0;I!==A;++I)v[I]=e[I];f.clippingState=v,this.numIntersection=x?this.numPlanes:0,this.numPlanes+=M}};function l(){c.value!==e&&(c.value=e,c.needsUpdate=n>0),t.numPlanes=n,t.numIntersection=0}function h(p,u,m,g){let x=p!==null?p.length:0,d=null;if(x!==0){if(d=c.value,g!==!0||d===null){let f=m+x*4,M=u.matrixWorldInverse;o.getNormalMatrix(M),(d===null||d.length<f)&&(d=new Float32Array(f));for(let A=0,v=m;A!==x;++A,v+=4)a.copy(p[A]).applyMatrix4(M,o),a.normal.toArray(d,v),d[v+3]=a.constant}c.value=d,c.needsUpdate=!0}return t.numPlanes=x,t.numIntersection=0,d}}var Bh=256,om=3,cm=20,su=256,ru=16,lm=3,hm=new J,um=new ne,So=class i{constructor(t){this._renderer=t,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new yo(t,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(t,e=0,n=.1,s=100,r={}){let{size:a=256,position:o=hm}=r,c=this._renderer;this._setSize(a);let l=this._allocateTarget(),h=this._getSourceTarget(!0);e>0&&(h.texture.mipmapsAutoUpdate=!1);let p=c.autoClear,u=c.autoClearColor,m=c.autoClearDepth,g=c.autoClearStencil,x=t.background;c.autoClear=!0,c.autoClearColor=!0,c.autoClearDepth=!0,c.autoClearStencil=!0,x===null&&(t.background=c.getClearColor(um));let d=new xs(n,s,h);return d.position.copy(o),d.update(c,t),c.autoClear=p,c.autoClearColor=u,c.autoClearDepth=m,c.autoClearStencil=g,t.background=x,e>0&&(h.texture.mipmapsAutoUpdate=!0,this._blur(l,e)),this._applyPMREM(l),l}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(t,e){return e>0?1-Math.sqrt(1-t/e):0}_setSize(t){this._cubeSize=Math.max(Bh,xo(t))}_fromTexture(t,e){t.mapping===ci||t.mapping===Ai?this._setSize(t.image.length===0?Bh:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4);let n=e||this._allocateTarget();return this._cubeMapGenerator.fromTexture(t,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let t=this._cubeSize,e=bo(t,!1,!1),n=Math.log2(t)-om;for(let s=0;s<=n;s++)e.texture.mipmaps.push({width:t>>s,height:t>>s});return e.texture.name="PMREM",e.texture.isPMREMTexture=!0,e}_getSourceTarget(t=!1){let e=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==e||t&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=bo(e,!0,t)),this._sourceTarget}_applyPMREM(t){this._ggxMaterial===null&&(this._ggxMaterial=fm(),this._integrationMaterial=dm());let e=this._cubeSize,n=t.texture.mipmaps.length-1,s=this._ggxMaterial.uniforms;s.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(e/ru);for(let a=0;a<=n;a++){let o=i.lodToRoughness(a,n);if(a>n-lm)r.roughness.value=o,this._cubeMapGenerator.render(t,a,this._integrationMaterial);else{let c=o>0?Math.log2(e)+.5*Math.log2(6/(su*Math.pow(o,4)))+.5:0;s.roughness.value=o,s.lodBias.value=c,this._cubeMapGenerator.render(t,a,this._ggxMaterial)}}}_blur(t,e){this._blurMaterial===null&&(this._blurMaterial=pm());let n=this._blurMaterial,s=n.uniforms,r=this._sourceTarget;s.sigma.value=Math.min(e,Math.PI)/Math.SQRT2,s.envMap.value=r.texture,this._cubeMapGenerator.render(t,0,n),s.envMap.value=t.texture,this._cubeMapGenerator.render(r,0,n)}};function fm(){return Ss("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${su}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function dm(){return Ss("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:ru}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function pm(){return Ss("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${cm}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function mm(i){let t=new WeakMap,e=new WeakMap,n=null;function s(u,m=!1){return u==null?null:m?a(u):r(u)}function r(u){if(u&&u.isTexture){let m=u.mapping;if(m===nr||m===ir)if(t.has(u)){let g=t.get(u).texture;return o(g,u.mapping)}else{let g=u.image;if(g&&g.height>0){let x=new dr(g.height);return x.fromEquirectangularTexture(i,u),t.set(u,x),u.addEventListener("dispose",l),o(x.texture,u.mapping)}else return null}}return u}function a(u){if(u&&u.isTexture&&u.isPMREMTexture!==!0){let m=u.mapping,g=m===nr||m===ir,x=m===ci||m===Ai;if(g||x){let d=e.get(u),f=d!==void 0?d.texture.pmremVersion:0;if(u.isRenderTargetTexture&&u.pmremVersion!==f)return n===null&&(n=new So(i)),d=g?n.fromEquirectangular(u,d):n.fromCubemap(u,d),d.texture.pmremVersion=u.pmremVersion,e.set(u,d),d.texture;if(d!==void 0)return d.texture;{let M=u.image;return g&&M&&M.height>0||x&&M&&c(M)?(n===null&&(n=new So(i)),d=g?n.fromEquirectangular(u):n.fromCubemap(u),d.texture.pmremVersion=u.pmremVersion,e.set(u,d),u.addEventListener("dispose",h),d.texture):null}}}return u}function o(u,m){return m===nr?u.mapping=ci:m===ir&&(u.mapping=Ai),u}function c(u){let m=0,g=6;for(let x=0;x<g;x++)u[x]!==void 0&&m++;return m===g}function l(u){let m=u.target;m.removeEventListener("dispose",l);let g=t.get(m);g!==void 0&&(t.delete(m),g.dispose())}function h(u){let m=u.target;m.removeEventListener("dispose",h);let g=e.get(m);g!==void 0&&(e.delete(m),g.dispose())}function p(){t=new WeakMap,e=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:s,dispose:p}}function gm(i){let t={};function e(n){if(t[n]!==void 0)return t[n];let s=i.getExtension(n);return t[n]=s,s}return{has:function(n){return e(n)!==null},init:function(){e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance"),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture"),e("WEBGL_render_shared_exponent")},get:function(n){let s=e(n);return s===null&&Tn("WebGLRenderer: "+n+" extension not supported."),s}}}function _m(i,t,e,n){let s={},r=new WeakMap,a=new FinalizationRegistry(g=>delete s[g]);function o(g){c(g.target)}function c(g){g.index!==null&&t.remove(g.index);for(let d in g.attributes)t.remove(g.attributes[d]);g.removeEventListener("dispose",o),delete s[g.id],a.unregister(g);let x=r.get(g);x&&(t.remove(x),r.delete(g)),n.releaseStatesOfGeometry(g),g.isInstancedBufferGeometry===!0&&delete g._maxInstanceCount,e.memory.geometries--}function l(g,x){return s[x.id]!==void 0||(x.addEventListener("dispose",o),s[x.id]=new WeakRef(x),a.register(x,x.id,x),e.memory.geometries++),x}function h(g){let x=g.attributes;for(let d in x)t.update(x[d],i.ARRAY_BUFFER)}function p(g){let x=g.index,d=g.attributes.position,f=0;if(d===void 0)return;let M=x!==null?x.count:d.count-1,A=d.count>=65535?qs:Ws,v=new A(Math.ceil(M/3)*6,1),I=v.array;if(x!==null){let _=x.array;f=x.version;for(let E=0,H=0;E<M;E+=3){let O=_[E+0],U=_[E+1],R=_[E+2];I[H++]=O,I[H++]=U,I[H++]=U,I[H++]=R,I[H++]=R,I[H++]=O}}else{f=d.version;for(let _=0,E=0;_<M;_+=3){let H=_+0,O=_+1,U=_+2;I[E++]=H,I[E++]=O,I[E++]=O,I[E++]=U,I[E++]=U,I[E++]=H}}v.version=f;let S=r.get(g);S&&t.remove(S),r.set(g,v)}function u(g){let x=r.get(g);if(x){let d=g.index;d!==null&&x.version<d.version&&p(g)}else p(g);return r.get(g)}function m(){for(let g in s){let x=s[g].deref();x!==void 0&&c(x)}}return{get:l,update:h,getWireframeAttribute:u,dispose:m}}function xm(i,t,e){let n;function s(p){n=p}let r,a;function o(p){r=p.type,a=p.bytesPerElement}function c(p,u){i.drawElements(n,u,r,p*a),e.update(u,n,1)}function l(p,u,m){m!==0&&(i.drawElementsInstanced(n,u,r,p*a,m),e.update(u,n,m))}function h(p,u,m){if(m===0)return;t.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,u,0,r,p,0,m);let x=0;for(let d=0;d<m;d++)x+=u[d];e.update(x,n,1)}this.setMode=s,this.setIndex=o,this.render=c,this.renderInstances=l,this.renderMultiDraw=h}function vm(i){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(e.calls++,a){case i.TRIANGLES:e.triangles+=o*(r/3);break;case i.LINES:e.lines+=o*(r/2);break;case i.LINE_STRIP:e.lines+=o*(r-1);break;case i.LINE_LOOP:e.lines+=o*r;break;case i.POINTS:e.points+=o*r;break;default:Jt("WebGLInfo: Unknown draw mode:",a);break}}function s(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:s,update:n}}function Mm(i,t,e){let n=new WeakMap,s=new Re;function r(a,o,c){let l=a.morphTargetInfluences,h=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,p=h!==void 0?h.length:0,u=n.get(o);if(u===void 0||u.count!==p){let H=function(){_.dispose(),n.delete(o),o.removeEventListener("dispose",H)};u!==void 0&&u.texture.dispose();let m=o.morphAttributes.position!==void 0,g=o.morphAttributes.normal!==void 0,x=o.morphAttributes.color!==void 0,d=o.morphAttributes.position||[],f=o.morphAttributes.normal||[],M=o.morphAttributes.color||[],A=0;m===!0&&(A=1),g===!0&&(A=2),x===!0&&(A=3);let v=o.attributes.position.count*A,I=1;v>t.maxTextureSize&&(I=Math.ceil(v/t.maxTextureSize),v=t.maxTextureSize);let S=new Float32Array(v*I*4*p),_=new Gs(S,v,I,p);_.type=An,_.needsUpdate=!0;let E=A*4;for(let O=0;O<p;O++){let U=d[O],R=f[O],T=M[O],w=v*I*4*O;for(let C=0;C<U.count;C++){let D=C*E;m===!0&&(s.fromBufferAttribute(U,C),S[w+D+0]=s.x,S[w+D+1]=s.y,S[w+D+2]=s.z,S[w+D+3]=0),g===!0&&(s.fromBufferAttribute(R,C),S[w+D+4]=s.x,S[w+D+5]=s.y,S[w+D+6]=s.z,S[w+D+7]=0),x===!0&&(s.fromBufferAttribute(T,C),S[w+D+8]=s.x,S[w+D+9]=s.y,S[w+D+10]=s.z,S[w+D+11]=T.itemSize===4?s.w:1)}}u={count:p,texture:_,size:new he(v,I)},n.set(o,u),o.addEventListener("dispose",H)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)c.getUniforms().setValue(i,"morphTexture",a.morphTexture,e);else{let m=0;for(let x=0;x<l.length;x++)m+=l[x];let g=o.morphTargetsRelative?1:1-m;c.getUniforms().setValue(i,"morphTargetBaseInfluence",g),c.getUniforms().setValue(i,"morphTargetInfluences",l)}c.getUniforms().setValue(i,"morphTargetsTexture",u.texture,e),c.getUniforms().setValue(i,"morphTargetsTextureSize",u.size)}return{update:r}}function ym(i,t,e,n,s){let r=new WeakMap;function a(l){let h=s.render.frame,p=l.geometry,u=t.get(l,p);if(r.get(u)!==h&&(t.update(u),r.set(u,h)),l.isInstancedMesh&&(l.hasEventListener("dispose",c)===!1&&l.addEventListener("dispose",c),r.get(l)!==h&&(e.update(l.instanceMatrix,i.ARRAY_BUFFER),l.instanceColor!==null&&e.update(l.instanceColor,i.ARRAY_BUFFER),r.set(l,h))),l.isSkinnedMesh){let m=l.skeleton;r.get(m)!==h&&(m.update(),r.set(m,h))}return u}function o(){r=new WeakMap}function c(l){let h=l.target;h.removeEventListener("dispose",c),n.releaseStatesOfObject(h),e.remove(h.instanceMatrix),h.instanceColor!==null&&e.remove(h.instanceColor)}return{update:a,dispose:o}}var bm={[Mc]:"LINEAR_TONE_MAPPING",[yc]:"REINHARD_TONE_MAPPING",[bc]:"CINEON_TONE_MAPPING",[Sc]:"ACES_FILMIC_TONE_MAPPING",[wc]:"AGX_TONE_MAPPING",[er]:"NEUTRAL_TONE_MAPPING",[Tc]:"CUSTOM_TONE_MAPPING"};function Sm(i,t,e,n,s,r){let a=new gn(t,e,{type:i,depthBuffer:s,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,c=null,l=null,h=new wn;h.setAttribute("position",new Ze([-1,3,0,-1,-1,0,3,-1,0],3)),h.setAttribute("uv",new Ze([0,2,0,0,2,0],2));let p=new _a({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),u=new jt(h,p),m=new tr(-1,1,1,-1,0,1),g=null,x=null,d=!1,f,M=null,A=[],v=!1,I=performance.now();this.setSize=function(S,_){a.setSize(S,_),o!==null&&o.setSize(S,_),c!==null&&c.setSize(S,_);for(let E=0;E<A.length;E++){let H=A[E];H.setSize&&H.setSize(S,_)}},this.setEffects=function(S){A=S,v=A.length>0&&A[0].isRenderPass===!0;let _=a.width,E=a.height;A.length>0&&o===null&&(o=new gn(_,E,{type:zn,depthBuffer:!1,stencilBuffer:!1}),c=new gn(_,E,{type:zn,depthBuffer:!1,stencilBuffer:!1}));let H=s===!0&&A.some(O=>O.needsDepthTexture===!0);H!==(a.depthTexture!==null)&&(H===!0&&l===null&&(l=new ai(_,E),r===!0&&(l.format=$n,l.type=Hi)),a.dispose(),a.depthTexture=H?l:null,a.resolveDepthBuffer=H,a.storeMultisampledDepthBuffer=H);for(let O=0;O<A.length;O++){let U=A[O];U.setSize&&U.setSize(_,E),H&&U.needsDepthTexture===!0&&U.setDepthTexture&&U.setDepthTexture(l)}},this.begin=function(S,_){if(d||S.toneMapping===Jn&&A.length===0)return!1;if(M=_,_!==null){let E=_.width,H=_.height;(a.width!==E||a.height!==H)&&this.setSize(E,H)}return v===!1&&S.setRenderTarget(a),f=S.toneMapping,S.toneMapping=Jn,!0},this.hasRenderPass=function(){return v},this.end=function(S){S.toneMapping=f,d=!0;let _=performance.now(),E=(_-I)/1e3;I=_;let H=a,O=o;for(let U=0;U<A.length;U++){let R=A[U];R.enabled!==!1&&(R.render(S,O,H,E),R.needsSwap!==!1&&(H=O,O=O===o?c:o))}if(g!==S.outputColorSpace||x!==S.toneMapping){g=S.outputColorSpace,x=S.toneMapping,p.defines={},xe.getTransfer(g)===we&&(p.defines.SRGB_TRANSFER="");let U=bm[x];U&&(p.defines[U]=""),p.needsUpdate=!0}p.uniforms.tDiffuse.value=H.texture,S.setRenderTarget(M),S.render(u,m),M=null,d=!1},this.isCompositing=function(){return d},this.dispose=function(){a.dispose(),o!==null&&o.dispose(),c!==null&&c.dispose(),l!==null&&l.dispose(),h.dispose(),p.dispose()}}var au=new on,ou=new ai(1,1),cu=new Ys(1),lu=new Gs,hu=new pa,uu=new Xs,zh=[],Gh=[],kh=new Float32Array(16),Vh=new Float32Array(9),Hh=new Float32Array(4);function Ts(i,t,e){let n=i[0];if(n<=0||n>0)return i;let s=t*e,r=zh[s];if(r===void 0&&(r=new Float32Array(s),zh[s]=r),t!==0){n.toArray(r,0);for(let a=1,o=0;a!==t;++a)o+=e,i[a].toArray(r,o)}return r}function He(i,t){if(i.length!==t.length)return!1;for(let e=0,n=i.length;e<n;e++)if(i[e]!==t[e])return!1;return!0}function We(i,t){for(let e=0,n=t.length;e<n;e++)i[e]=t[e]}function wo(i,t){let e=Gh[t];e===void 0&&(e=new Int32Array(t),Gh[t]=e);for(let n=0;n!==t;++n)e[n]=i.allocateTextureUnit();return e}function Tm(i,t){let e=this.cache;e[0]!==t&&(i.uniform1f(this.addr,t),e[0]=t)}function wm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(He(e,t))return;i.uniform2fv(this.addr,t),We(e,t)}}function Am(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(i.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(He(e,t))return;i.uniform3fv(this.addr,t),We(e,t)}}function Em(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(He(e,t))return;i.uniform4fv(this.addr,t),We(e,t)}}function Cm(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(He(e,t))return;i.uniformMatrix2fv(this.addr,!1,t),We(e,t)}else{if(He(e,n))return;Hh.set(n),i.uniformMatrix2fv(this.addr,!1,Hh),We(e,n)}}function Rm(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(He(e,t))return;i.uniformMatrix3fv(this.addr,!1,t),We(e,t)}else{if(He(e,n))return;Vh.set(n),i.uniformMatrix3fv(this.addr,!1,Vh),We(e,n)}}function Im(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(He(e,t))return;i.uniformMatrix4fv(this.addr,!1,t),We(e,t)}else{if(He(e,n))return;kh.set(n),i.uniformMatrix4fv(this.addr,!1,kh),We(e,n)}}function Pm(i,t){let e=this.cache;t=Number(t),e[0]!==t&&(i.uniform1i(this.addr,t),e[0]=t)}function Lm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(He(e,t))return;i.uniform2iv(this.addr,t),We(e,t)}}function Dm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(He(e,t))return;i.uniform3iv(this.addr,t),We(e,t)}}function Nm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(He(e,t))return;i.uniform4iv(this.addr,t),We(e,t)}}function Um(i,t){let e=this.cache;e[0]!==t&&(i.uniform1ui(this.addr,t),e[0]=t)}function Fm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(He(e,t))return;i.uniform2uiv(this.addr,t),We(e,t)}}function Om(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(He(e,t))return;i.uniform3uiv(this.addr,t),We(e,t)}}function Bm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(He(e,t))return;i.uniform4uiv(this.addr,t),We(e,t)}}function Ao(i){return i.version===0&&(i.compareFunction=Oc,i.needsUpdate=!0),i}function zm(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_2D_SHADOW?r=Ao(ou):r=au,e.setTexture2D(t||r,s)}function Gm(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTexture3D(t||hu,s)}function km(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_CUBE_SHADOW?r=Ao(cu):r=uu,e.setTextureCube(t||r,s)}function Vm(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTexture2DArray(t||lu,s)}function Hm(i){switch(i){case 5126:return Tm;case 35664:return wm;case 35665:return Am;case 35666:return Em;case 35674:return Cm;case 35675:return Rm;case 35676:return Im;case 5124:case 35670:return Pm;case 35667:case 35671:return Lm;case 35668:case 35672:return Dm;case 35669:case 35673:return Nm;case 5125:return Um;case 36294:return Fm;case 36295:return Om;case 36296:return Bm;case 35678:case 36198:case 36298:case 36306:case 35682:return zm;case 35679:case 36299:case 36307:return Gm;case 35680:case 36300:case 36308:case 36293:return km;case 36289:case 36303:case 36311:case 36292:return Vm}}function Wm(i,t){i.uniform1fv(this.addr,t)}function qm(i,t){let e=Ts(t,this.size,2);i.uniform2fv(this.addr,e)}function Xm(i,t){let e=Ts(t,this.size,3);i.uniform3fv(this.addr,e)}function Ym(i,t){let e=Ts(t,this.size,4);i.uniform4fv(this.addr,e)}function Zm(i,t){let e=Ts(t,this.size,4);i.uniformMatrix2fv(this.addr,!1,e)}function Jm(i,t){let e=Ts(t,this.size,9);i.uniformMatrix3fv(this.addr,!1,e)}function $m(i,t){let e=Ts(t,this.size,16);i.uniformMatrix4fv(this.addr,!1,e)}function Km(i,t){i.uniform1iv(this.addr,t)}function Qm(i,t){i.uniform2iv(this.addr,t)}function jm(i,t){i.uniform3iv(this.addr,t)}function t0(i,t){i.uniform4iv(this.addr,t)}function e0(i,t){i.uniform1uiv(this.addr,t)}function n0(i,t){i.uniform2uiv(this.addr,t)}function i0(i,t){i.uniform3uiv(this.addr,t)}function s0(i,t){i.uniform4uiv(this.addr,t)}function r0(i,t,e){let n=this.cache,s=t.length,r=wo(e,s);He(n,r)||(i.uniform1iv(this.addr,r),We(n,r));let a;this.type===i.SAMPLER_2D_SHADOW?a=Ao(ou):a=au;for(let o=0;o!==s;++o)e.setTexture2D(t[o]||a,r[o])}function a0(i,t,e){let n=this.cache,s=t.length,r=wo(e,s);He(n,r)||(i.uniform1iv(this.addr,r),We(n,r));for(let a=0;a!==s;++a)e.setTexture3D(t[a]||hu,r[a])}function o0(i,t,e){let n=this.cache,s=t.length,r=wo(e,s);He(n,r)||(i.uniform1iv(this.addr,r),We(n,r));let a;this.type===i.SAMPLER_CUBE_SHADOW?a=Ao(cu):a=uu;for(let o=0;o!==s;++o)e.setTextureCube(t[o]||a,r[o])}function c0(i,t,e){let n=this.cache,s=t.length,r=wo(e,s);He(n,r)||(i.uniform1iv(this.addr,r),We(n,r));for(let a=0;a!==s;++a)e.setTexture2DArray(t[a]||lu,r[a])}function l0(i){switch(i){case 5126:return Wm;case 35664:return qm;case 35665:return Xm;case 35666:return Ym;case 35674:return Zm;case 35675:return Jm;case 35676:return $m;case 5124:case 35670:return Km;case 35667:case 35671:return Qm;case 35668:case 35672:return jm;case 35669:case 35673:return t0;case 5125:return e0;case 36294:return n0;case 36295:return i0;case 36296:return s0;case 35678:case 36198:case 36298:case 36306:case 35682:return r0;case 35679:case 36299:case 36307:return a0;case 35680:case 36300:case 36308:case 36293:return o0;case 36289:case 36303:case 36311:case 36292:return c0}}var Zc=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.setValue=Hm(e.type)}},Jc=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=l0(e.type)}},$c=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,n){let s=this.seq;for(let r=0,a=s.length;r!==a;++r){let o=s[r];o.setValue(t,e[o.id],n)}}},qc=/(\w+)(\])?(\[|\.)?/g;function Wh(i,t){i.seq.push(t),i.map[t.id]=t}function h0(i,t,e){let n=i.name,s=n.length;for(qc.lastIndex=0;;){let r=qc.exec(n),a=qc.lastIndex,o=r[1],c=r[2]==="]",l=r[3];if(c&&(o=o|0),l===void 0||l==="["&&a+2===s){Wh(e,l===void 0?new Zc(o,i,t):new Jc(o,i,t));break}else{let p=e.map[o];p===void 0&&(p=new $c(o),Wh(e,p)),e=p}}}var bs=class{constructor(t,e){this.seq=[],this.map={};let n=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let a=0;a<n;++a){let o=t.getActiveUniform(e,a),c=t.getUniformLocation(e,o.name);h0(o,c,this)}let s=[],r=[];for(let a of this.seq)a.type===t.SAMPLER_2D_SHADOW||a.type===t.SAMPLER_CUBE_SHADOW||a.type===t.SAMPLER_2D_ARRAY_SHADOW?s.push(a):r.push(a);s.length>0&&(this.seq=s.concat(r))}setValue(t,e,n,s){let r=this.map[e];r!==void 0&&r.setValue(t,n,s)}setOptional(t,e,n){let s=e[n];s!==void 0&&this.setValue(t,n,s)}static upload(t,e,n,s){for(let r=0,a=e.length;r!==a;++r){let o=e[r],c=n[o.id];c.needsUpdate!==!1&&o.setValue(t,c.value,s)}}static seqWithValue(t,e){let n=[];for(let s=0,r=t.length;s!==r;++s){let a=t[s];a.id in e&&n.push(a)}return n}};function qh(i,t,e){let n=i.createShader(t);return i.shaderSource(n,e),i.compileShader(n),n}var u0=37297,f0=0;function d0(i,t){let e=i.split(`
`),n=[],s=Math.max(t-6,0),r=Math.min(t+6,e.length);for(let a=s;a<r;a++){let o=a+1;n.push(`${o===t?">":" "} ${o}: ${e[a]}`)}return n.join(`
`)}var Xh=new te;function p0(i){xe._getMatrix(Xh,xe.workingColorSpace,i);let t=`mat3( ${Xh.elements.map(e=>e.toFixed(4))} )`;switch(xe.getTransfer(i)){case Bs:return[t,"LinearTransferOETF"];case we:return[t,"sRGBTransferOETF"];default:return Qt("WebGLProgram: Unsupported color space: ",i),[t,"LinearTransferOETF"]}}function Yh(i,t,e){let n=i.getShaderParameter(t,i.COMPILE_STATUS),r=(i.getShaderInfoLog(t)||"").trim();if(n&&r==="")return"";let a=/ERROR: 0:(\d+)/.exec(r);if(a){let o=parseInt(a[1]);return e.toUpperCase()+`

`+r+`

`+d0(i.getShaderSource(t),o)}else return r}function m0(i,t){let e=p0(t);return[`vec4 ${i}( vec4 value ) {`,`	return ${e[1]}( vec4( ${e[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var g0={[Mc]:"Linear",[yc]:"Reinhard",[bc]:"Cineon",[Sc]:"ACESFilmic",[wc]:"AgX",[er]:"Neutral",[Tc]:"Custom"};function _0(i,t){let e=g0[t];return e===void 0?(Qt("WebGLProgram: Unsupported toneMapping:",t),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}var Mo=new J;function x0(){xe.getLuminanceCoefficients(Mo);let i=Mo.x.toFixed(4),t=Mo.y.toFixed(4),e=Mo.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${t}, ${e} );`,"	return dot( weights, rgb );","}"].join(`
`)}function v0(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(fr).join(`
`)}function M0(i){let t=[];for(let e in i){let n=i[e];n!==!1&&t.push("#define "+e+" "+n)}return t.join(`
`)}function y0(i,t){let e={},n=i.getProgramParameter(t,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(t,s),a=r.name,o=1;r.type===i.FLOAT_MAT2&&(o=2),r.type===i.FLOAT_MAT3&&(o=3),r.type===i.FLOAT_MAT4&&(o=4),e[a]={type:r.type,location:i.getAttribLocation(t,a),locationSize:o}}return e}function fr(i){return i!==""}function Zh(i,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,t.numSunLights).replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,t.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,t.numLightProbeGrids)}function Jh(i,t){return i.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}var b0=/^[ \t]*#include +<([\w\d./]+)>/gm;function Kc(i){return i.replace(b0,S0)}function S0(i,t){let e=ce[t];if(e===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+t+">");return Kc(e)}var T0=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function $h(i){return i.replace(T0,w0)}function w0(i,t,e,n){let s="";for(let r=parseInt(t);r<parseInt(e);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function Kh(i){let t=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?t+=`
#define HIGH_PRECISION`:i.precision==="mediump"?t+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(t+=`
#define LOW_PRECISION`),t}var A0={[Gi]:"SHADOWMAP_TYPE_PCF",[vs]:"SHADOWMAP_TYPE_VSM"};function E0(i){return A0[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var C0={[Ai]:"ENVMAP_MODE_REFRACTION"};function R0(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":C0[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var I0={[vc]:"ENVMAP_BLENDING_MULTIPLY",[mh]:"ENVMAP_BLENDING_MIX",[gh]:"ENVMAP_BLENDING_ADD"};function P0(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":I0[i.combine]||"ENVMAP_BLENDING_NONE"}function L0(i,t,e,n){let s=i.getContext(),r=e.defines,a=e.vertexShader,o=e.fragmentShader,c=E0(e),l=e.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",h=R0(e),p=P0(e),u=v0(e),m=M0(r),g=s.createProgram(),x,d,f=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(x=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,m].filter(fr).join(`
`),x.length>0&&(x+=`
`),d=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,m].filter(fr).join(`
`),d.length>0&&(d+=`
`)):(x=[Kh(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,m,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.batchingColor?"#define USE_BATCHING_COLOR":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.instancingMorph?"#define USE_INSTANCING_MORPH":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+h:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+e.diffuseRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexNormals?"#define HAS_NORMAL":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(fr).join(`
`),d=[Kh(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,m,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+l:"",e.envMap?"#define "+h:"",e.envMap?"#define "+p:"",e.envMapPMREM?"#define ENVMAP_MAX_LOD "+e.envMapMaxLod+".0":"",e.envMapPMREM?"#define ENVMAP_SIZE "+e.envMapSize+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",e.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",e.dispersion?"#define USE_DISPERSION":"",e.retroreflection?"#define USE_RETROREFLECTION":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor?"#define USE_COLOR":"",e.vertexAlphas||e.batchingColor?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==Jn?"#define TONE_MAPPING":"",e.toneMapping!==Jn?ce.tonemapping_pars_fragment:"",e.toneMapping!==Jn?_0("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",ce.colorspace_pars_fragment,m0("linearToOutputTexel",e.outputColorSpace),x0(),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter(fr).join(`
`)),a=Kc(a),a=Zh(a,e),a=Jh(a,e),o=Kc(o),o=Zh(o,e),o=Jh(o,e),a=$h(a),o=$h(o),e.isRawShaderMaterial!==!0&&(f=`#version 300 es
`,x=[u,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+x,d=["#define varying in",e.glslVersion===Bc?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===Bc?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+d);let M=f+x+a,A=f+d+o,v=qh(s,s.VERTEX_SHADER,M),I=qh(s,s.FRAGMENT_SHADER,A);s.attachShader(g,v),s.attachShader(g,I),e.index0AttributeName!==void 0?s.bindAttribLocation(g,0,e.index0AttributeName):e.hasPositionAttribute===!0&&s.bindAttribLocation(g,0,"position"),s.linkProgram(g);function S(O){if(i.debug.checkShaderErrors){let U=s.getProgramInfoLog(g)||"",R=s.getShaderInfoLog(v)||"",T=s.getShaderInfoLog(I)||"",w=U.trim(),C=R.trim(),D=T.trim(),F=!0,G=!0;if(s.getProgramParameter(g,s.LINK_STATUS)===!1)if(F=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,g,v,I);else{let N=Yh(s,v,"vertex"),z=Yh(s,I,"fragment");Jt("WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(g,s.VALIDATE_STATUS)+`

Material Name: `+O.name+`
Material Type: `+O.type+`

Program Info Log: `+w+`
`+N+`
`+z)}else w!==""?Qt("WebGLProgram: Program Info Log:",w):(C===""||D==="")&&(G=!1);G&&(O.diagnostics={runnable:F,programLog:w,vertexShader:{log:C,prefix:x},fragmentShader:{log:D,prefix:d}})}s.deleteShader(v),s.deleteShader(I),_=new bs(s,g),E=y0(s,g)}let _;this.getUniforms=function(){return _===void 0&&S(this),_};let E;this.getAttributes=function(){return E===void 0&&S(this),E};let H=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return H===!1&&(H=s.getProgramParameter(g,u0)),H},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(g),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=f0++,this.cacheKey=t,this.usedTimes=1,this.program=g,this.vertexShader=v,this.fragmentShader=I,this}var D0=0,Qc=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t,e,n){let s=this._getShaderCacheForMaterial(t);return s.has(e)===!1&&(s.add(e),e.usedTimes++),s.has(n)===!1&&(s.add(n),n.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let n of e)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(t),this}getVertexShaderStage(t){return this._getShaderStage(t.vertexShader)}getFragmentShaderStage(t){return this._getShaderStage(t.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,n=e.get(t);return n===void 0&&(n=new Set,e.set(t,n)),n}_getShaderStage(t){let e=this.shaderCache,n=e.get(t);return n===void 0&&(n=new jc(t),e.set(t,n)),n}},jc=class{constructor(t){this.id=D0++,this.code=t,this.usedTimes=0}};function N0(i){return i===Ei||i===cr||i===lr}function U0(i,t,e,n,s,r){let a=new ks,o=new Qc,c=new Set,l=[],h=new Map,p=n.logarithmicDepthBuffer,u={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function m(_){return c.add(_),_===0?"uv":`uv${_}`}function g(_,E,H,O,U,R){let T=O.fog,w=U.geometry,C=_.isMeshStandardMaterial||_.isMeshLambertMaterial||_.isMeshPhongMaterial?O.environment:null,D=_.isMeshStandardMaterial||_.isMeshLambertMaterial&&!_.envMap||_.isMeshPhongMaterial&&!_.envMap,F=t.get(_.envMap||C,D),G=u[_.type],N=n.precision;_.precision!==null&&(N=n.getMaxPrecision(_.precision),N!==_.precision&&Qt("WebGLProgram.getParameters:",_.precision,"not supported, using",N,"instead."));let z=w.morphAttributes.position||w.morphAttributes.normal||w.morphAttributes.color,X=z!==void 0?z.length:0,V=0;w.morphAttributes.position!==void 0&&(V=1),w.morphAttributes.normal!==void 0&&(V=2),w.morphAttributes.color!==void 0&&(V=3);let Q,k,q,et;if(G){let It=Qn[G];Q=It.vertexShader,k=It.fragmentShader}else{Q=_.vertexShader,k=_.fragmentShader;let It=o.getVertexShaderStage(_),oe=o.getFragmentShaderStage(_);o.update(_,It,oe),q=It.id,et=oe.id}let st=i.getRenderTarget(),nt=i.state.buffers.depth.getReversed(),ut=U.isInstancedMesh===!0,_t=U.isBatchedMesh===!0,ot=!!_.map,Mt=!!_.matcap,Rt=!!F,pt=Rt&&F.isPMREMTexture===!0,wt=!!_.aoMap,Ot=!!_.lightMap,se=!!_.bumpMap&&_.wireframe===!1,Wt=!!_.normalMap,be=!!_.displacementMap,Me=!!_.emissiveMap,ge=!!_.metalnessMap,Te=!!_.roughnessMap,Yt=_.anisotropy>0,L=_.clearcoat>0,Tt=_.diffuseRoughness>0,Dt=_.dispersion>0,xt=_.retroreflectivity>0,ct=_.iridescence>0,ue=_.sheen>0,Bt=_.transmission>0,Zt=Yt&&!!_.anisotropyMap,P=L&&!!_.clearcoatMap,y=L&&!!_.clearcoatNormalMap,Y=L&&!!_.clearcoatRoughnessMap,ht=Tt&&!!_.diffuseRoughnessMap,at=ct&&!!_.iridescenceMap,yt=ct&&!!_.iridescenceThicknessMap,ft=ue&&!!_.sheenColorMap,K=ue&&!!_.sheenRoughnessMap,it=!!_.specularMap,vt=!!_.specularColorMap,bt=!!_.specularIntensityMap,B=Bt&&!!_.transmissionMap,j=Bt&&!!_.thicknessMap,rt=!!_.gradientMap,mt=!!_.alphaMap,St=_.alphaTest>0,At=!!_.alphaHash,qt=!!_.extensions,lt=Jn;_.toneMapped&&(st===null||st.isXRRenderTarget===!0)&&(lt=i.toneMapping);let $t=pt?F.isCompressedCubeTexture?F.image[0].mipmaps:F.mipmaps:null,zt={shaderID:G,shaderType:_.type,shaderName:_.name,vertexShader:Q,fragmentShader:k,defines:_.defines,customVertexShaderID:q,customFragmentShaderID:et,isRawShaderMaterial:_.isRawShaderMaterial===!0,glslVersion:_.glslVersion,precision:N,batching:_t,batchingColor:_t&&U._colorsTexture!==null,instancing:ut,instancingColor:ut&&U.instanceColor!==null,instancingMorph:ut&&U.morphTexture!==null,outputColorSpace:st===null?i.outputColorSpace:st.isXRRenderTarget===!0?st.texture.colorSpace:xe.workingColorSpace,alphaToCoverage:!!_.alphaToCoverage,map:ot,matcap:Mt,envMap:Rt,envMapMode:Rt&&F.mapping,envMapPMREM:pt,envMapMaxLod:pt?$t.length-1:null,envMapSize:pt?$t[0].width:null,aoMap:wt,lightMap:Ot,bumpMap:se,normalMap:Wt,displacementMap:be,emissiveMap:Me,normalMapObjectSpace:Wt&&_.normalMapType===vh,normalMapTangentSpace:Wt&&_.normalMapType===_o,packedNormalMap:Wt&&_.normalMapType===_o&&N0(_.normalMap.format),metalnessMap:ge,roughnessMap:Te,anisotropy:Yt,anisotropyMap:Zt,clearcoat:L,clearcoatMap:P,clearcoatNormalMap:y,clearcoatRoughnessMap:Y,diffuseRoughness:Tt,diffuseRoughnessMap:ht,dispersion:Dt,retroreflection:xt,iridescence:ct,iridescenceMap:at,iridescenceThicknessMap:yt,sheen:ue,sheenColorMap:ft,sheenRoughnessMap:K,specularMap:it,specularColorMap:vt,specularIntensityMap:bt,transmission:Bt,transmissionMap:B,thicknessMap:j,gradientMap:rt,opaque:_.transparent===!1&&_.blending===Ms&&_.alphaToCoverage===!1,alphaMap:mt,alphaTest:St,alphaHash:At,combine:_.combine,mapUv:ot&&m(_.map.channel),aoMapUv:wt&&m(_.aoMap.channel),lightMapUv:Ot&&m(_.lightMap.channel),bumpMapUv:se&&m(_.bumpMap.channel),normalMapUv:Wt&&m(_.normalMap.channel),displacementMapUv:be&&m(_.displacementMap.channel),emissiveMapUv:Me&&m(_.emissiveMap.channel),metalnessMapUv:ge&&m(_.metalnessMap.channel),roughnessMapUv:Te&&m(_.roughnessMap.channel),anisotropyMapUv:Zt&&m(_.anisotropyMap.channel),clearcoatMapUv:P&&m(_.clearcoatMap.channel),clearcoatNormalMapUv:y&&m(_.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:Y&&m(_.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ht&&m(_.diffuseRoughnessMap.channel),iridescenceMapUv:at&&m(_.iridescenceMap.channel),iridescenceThicknessMapUv:yt&&m(_.iridescenceThicknessMap.channel),sheenColorMapUv:ft&&m(_.sheenColorMap.channel),sheenRoughnessMapUv:K&&m(_.sheenRoughnessMap.channel),specularMapUv:it&&m(_.specularMap.channel),specularColorMapUv:vt&&m(_.specularColorMap.channel),specularIntensityMapUv:bt&&m(_.specularIntensityMap.channel),transmissionMapUv:B&&m(_.transmissionMap.channel),thicknessMapUv:j&&m(_.thicknessMap.channel),alphaMapUv:mt&&m(_.alphaMap.channel),vertexTangents:!!w.attributes.tangent&&(Wt||Yt),vertexNormals:!!w.attributes.normal,vertexColors:_.vertexColors,vertexAlphas:_.vertexColors===!0&&!!w.attributes.color&&w.attributes.color.itemSize===4,pointsUvs:U.isPoints===!0&&!!w.attributes.uv&&(ot||mt),fog:!!T,useFog:_.fog===!0,fogExp2:!!T&&T.isFogExp2,flatShading:_.wireframe===!1&&(_.flatShading===!0||w.attributes.normal===void 0&&Wt===!1&&(_.isMeshLambertMaterial||_.isMeshPhongMaterial||_.isMeshStandardMaterial||_.isMeshPhysicalMaterial)),sizeAttenuation:_.sizeAttenuation===!0,logarithmicDepthBuffer:p,reversedDepthBuffer:nt,skinning:U.isSkinnedMesh===!0,hasPositionAttribute:w.attributes.position!==void 0,morphTargets:w.morphAttributes.position!==void 0,morphNormals:w.morphAttributes.normal!==void 0,morphColors:w.morphAttributes.color!==void 0,morphTargetsCount:X,morphTextureStride:V,numSunLights:E.sun.length,numDirLights:E.directional.length,numPointLights:E.point.length,numSpotLights:E.spot.length,numSpotLightMaps:E.spotLightMap.length,numRectAreaLights:E.rectArea.length,numHemiLights:E.hemi.length,numSunLightShadows:E.sunShadowMap.length,numDirLightShadows:E.directionalShadowMap.length,numPointLightShadows:E.pointShadowMap.length,numSpotLightShadows:E.spotShadowMap.length,numSpotLightShadowsWithMaps:E.numSpotLightShadowsWithMaps,numLightProbeGrids:R.filter(It=>It.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:_.dithering,shadowMapEnabled:i.shadowMap.enabled&&H.length>0,shadowMapType:i.shadowMap.type,toneMapping:lt,decodeVideoTexture:ot&&_.map.isVideoTexture===!0&&xe.getTransfer(_.map.colorSpace)===we,decodeVideoTextureEmissive:Me&&_.emissiveMap.isVideoTexture===!0&&xe.getTransfer(_.emissiveMap.colorSpace)===we,premultipliedAlpha:_.premultipliedAlpha,doubleSided:_.side===hn,flipSided:_.side===Je,useDepthPacking:_.depthPacking>=0,depthPacking:_.depthPacking||0,index0AttributeName:_.index0AttributeName,extensionClipCullDistance:qt&&_.extensions.clipCullDistance===!0&&e.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(qt&&_.extensions.multiDraw===!0||_t)&&e.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:e.has("KHR_parallel_shader_compile"),customProgramCacheKey:_.customProgramCacheKey()};return zt.vertexUv1s=c.has(1),zt.vertexUv2s=c.has(2),zt.vertexUv3s=c.has(3),c.clear(),zt}function x(_){let E=[];if(_.shaderID?E.push(_.shaderID):(E.push(_.customVertexShaderID),E.push(_.customFragmentShaderID)),_.defines!==void 0)for(let H in _.defines)E.push(H),E.push(_.defines[H]);return _.isRawShaderMaterial===!1&&(d(E,_),f(E,_)),E.push(_.customProgramCacheKey),E.join()}function d(_,E){_.push(E.precision),_.push(E.outputColorSpace),_.push(E.envMapMode),_.push(E.envMapPMREM),_.push(E.envMapMaxLod),_.push(E.envMapSize),_.push(E.mapUv),_.push(E.alphaMapUv),_.push(E.lightMapUv),_.push(E.aoMapUv),_.push(E.bumpMapUv),_.push(E.normalMapUv),_.push(E.displacementMapUv),_.push(E.emissiveMapUv),_.push(E.metalnessMapUv),_.push(E.roughnessMapUv),_.push(E.anisotropyMapUv),_.push(E.clearcoatMapUv),_.push(E.clearcoatNormalMapUv),_.push(E.clearcoatRoughnessMapUv),_.push(E.diffuseRoughnessMapUv),_.push(E.iridescenceMapUv),_.push(E.iridescenceThicknessMapUv),_.push(E.sheenColorMapUv),_.push(E.sheenRoughnessMapUv),_.push(E.specularMapUv),_.push(E.specularColorMapUv),_.push(E.specularIntensityMapUv),_.push(E.transmissionMapUv),_.push(E.thicknessMapUv),_.push(E.combine),_.push(E.fogExp2),_.push(E.sizeAttenuation),_.push(E.morphTargetsCount),_.push(E.numSunLights),_.push(E.numDirLights),_.push(E.numPointLights),_.push(E.numSpotLights),_.push(E.numSpotLightMaps),_.push(E.numHemiLights),_.push(E.numRectAreaLights),_.push(E.numSunLightShadows),_.push(E.numDirLightShadows),_.push(E.numPointLightShadows),_.push(E.numSpotLightShadows),_.push(E.numSpotLightShadowsWithMaps),_.push(E.numLightProbeGrids),_.push(E.shadowMapType),_.push(E.toneMapping),_.push(E.numClippingPlanes),_.push(E.numClipIntersection),_.push(E.depthPacking)}function f(_,E){a.disableAll(),E.instancing&&a.enable(0),E.instancingColor&&a.enable(1),E.instancingMorph&&a.enable(2),E.matcap&&a.enable(3),E.envMap&&a.enable(4),E.normalMapObjectSpace&&a.enable(5),E.normalMapTangentSpace&&a.enable(6),E.clearcoat&&a.enable(7),E.iridescence&&a.enable(8),E.alphaTest&&a.enable(9),E.vertexColors&&a.enable(10),E.vertexAlphas&&a.enable(11),E.vertexUv1s&&a.enable(12),E.vertexUv2s&&a.enable(13),E.vertexUv3s&&a.enable(14),E.vertexTangents&&a.enable(15),E.anisotropy&&a.enable(16),E.alphaHash&&a.enable(17),E.batching&&a.enable(18),E.dispersion&&a.enable(19),E.retroreflection&&a.enable(24),E.diffuseRoughness&&a.enable(25),E.batchingColor&&a.enable(20),E.gradientMap&&a.enable(21),E.packedNormalMap&&a.enable(22),E.vertexNormals&&a.enable(23),_.push(a.mask),a.disableAll(),E.fog&&a.enable(0),E.useFog&&a.enable(1),E.flatShading&&a.enable(2),E.logarithmicDepthBuffer&&a.enable(3),E.reversedDepthBuffer&&a.enable(4),E.skinning&&a.enable(5),E.morphTargets&&a.enable(6),E.morphNormals&&a.enable(7),E.morphColors&&a.enable(8),E.premultipliedAlpha&&a.enable(9),E.shadowMapEnabled&&a.enable(10),E.doubleSided&&a.enable(11),E.flipSided&&a.enable(12),E.useDepthPacking&&a.enable(13),E.dithering&&a.enable(14),E.transmission&&a.enable(15),E.sheen&&a.enable(16),E.opaque&&a.enable(17),E.pointsUvs&&a.enable(18),E.decodeVideoTexture&&a.enable(19),E.decodeVideoTextureEmissive&&a.enable(20),E.alphaToCoverage&&a.enable(21),E.numLightProbeGrids>0&&a.enable(22),E.hasPositionAttribute&&a.enable(23),_.push(a.mask)}function M(_){let E=u[_.type],H;if(E){let O=Qn[E];H=Lh.clone(O.uniforms)}else H=_.uniforms;return H}function A(_,E){let H=h.get(E);return H!==void 0?++H.usedTimes:(H=new L0(i,E,_,s),l.push(H),h.set(E,H)),H}function v(_){if(--_.usedTimes===0){let E=l.indexOf(_);l[E]=l[l.length-1],l.pop(),h.delete(_.cacheKey),_.destroy()}}function I(_){o.remove(_)}function S(){o.dispose()}return{getParameters:g,getProgramCacheKey:x,getUniforms:M,acquireProgram:A,releaseProgram:v,releaseShaderCache:I,programs:l,dispose:S}}function F0(){let i=new WeakMap;function t(a){return i.has(a)}function e(a){let o=i.get(a);return o===void 0&&(o={},i.set(a,o)),o}function n(a){i.delete(a)}function s(a,o,c){i.get(a)[o]=c}function r(){i=new WeakMap}return{has:t,get:e,remove:n,update:s,dispose:r}}function O0(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.material.id!==t.material.id?i.material.id-t.material.id:i.materialVariant!==t.materialVariant?i.materialVariant-t.materialVariant:i.z!==t.z?i.z-t.z:i.id-t.id}function Qh(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.z!==t.z?t.z-i.z:i.id-t.id}function jh(){let i=[],t=0,e=[],n=[],s=[];function r(){t=0,e.length=0,n.length=0,s.length=0}function a(u){let m=0;return u.isInstancedMesh&&(m+=2),u.isSkinnedMesh&&(m+=1),m}function o(u,m,g,x,d,f){let M=i[t];return M===void 0?(M={id:u.id,object:u,geometry:m,material:g,materialVariant:a(u),groupOrder:x,renderOrder:u.renderOrder,z:d,group:f},i[t]=M):(M.id=u.id,M.object=u,M.geometry=m,M.material=g,M.materialVariant=a(u),M.groupOrder=x,M.renderOrder=u.renderOrder,M.z=d,M.group=f),t++,M}function c(u,m,g,x,d,f,M){M.reversedDepth===!0&&(d=-d);let A=o(u,m,g,x,d,f);g.transmission>0?n.push(A):g.transparent===!0?s.push(A):e.push(A)}function l(u,m,g,x,d,f){let M=o(u,m,g,x,d,f);g.transmission>0?n.unshift(M):g.transparent===!0?s.unshift(M):e.unshift(M)}function h(u,m){e.length>1&&e.sort(u||O0),n.length>1&&n.sort(m||Qh),s.length>1&&s.sort(m||Qh)}function p(){for(let u=t,m=i.length;u<m;u++){let g=i[u];if(g.id===null)break;g.id=null,g.object=null,g.geometry=null,g.material=null,g.group=null}}return{opaque:e,transmissive:n,transparent:s,init:r,push:c,unshift:l,finish:p,sort:h}}function B0(){let i=new WeakMap;function t(n,s){let r=i.get(n),a;return r===void 0?(a=new jh,i.set(n,[a])):s>=r.length?(a=new jh,r.push(a)):a=r[s],a}function e(){i=new WeakMap}return{get:t,dispose:e}}function z0(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"SunLight":case"DirectionalLight":e={direction:new J,color:new ne};break;case"SpotLight":e={position:new J,direction:new J,color:new ne,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new J,color:new ne,distance:0,decay:0};break;case"HemisphereLight":e={direction:new J,skyColor:new ne,groundColor:new ne};break;case"RectAreaLight":e={color:new ne,position:new J,halfWidth:new J,halfHeight:new J};break}return i[t.id]=e,e}}}function G0(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"SunLight":case"DirectionalLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new he};break;case"SpotLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new he};break;case"PointLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new he,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[t.id]=e,e}}}var k0=0;function V0(i,t){return(t.castShadow?2:0)-(i.castShadow?2:0)+(t.map?1:0)-(i.map?1:0)}function H0(i){let t=new z0,e=G0(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},s=new J,r=new Ce,a=new Ce;function o(l){let h=0,p=0,u=0,m=0,g=0,x=0,d=0,f=0,M=0,A=0,v=0,I=0,S=0,_=0,E=0,H=0;l.sort(V0);for(let U=0,R=l.length;U<R;U++){let T=l[U],w=T.color,C=T.intensity,D=T.distance,F=null;if(T.shadow&&T.shadow.map&&(T.shadow.map.texture.format===Ei?F=T.shadow.map.texture:F=T.shadow.map.depthTexture||T.shadow.map.texture),T.isAmbientLight)h+=w.r*C,p+=w.g*C,u+=w.b*C;else if(T.isSunLight){let G=t.get(T);if(G.color.copy(T.color).multiplyScalar(T.intensity),T.castShadow){let N=T.shadow,z=e.get(T);z.shadowIntensity=N.intensity,z.shadowBias=N.bias,z.shadowNormalBias=N.normalBias,z.shadowRadius=N.radius,z.shadowMapSize.copy(N.mapSize).multiply(N.getFrameExtents()),n.sunShadow[g]=z,n.sunShadowMap[g]=F;let X=N.getViewportCount();for(let V=0;V<X;V++)n.sunShadowMatrix[x+V]=N.getMatrix(V),n.sunShadowCascade[x+V]=N._cascadeData[V];x+=X,g++}n.sun[m]=G,m++}else if(T.isDirectionalLight){let G=t.get(T);if(G.color.copy(T.color).multiplyScalar(T.intensity),T.castShadow){let N=T.shadow,z=e.get(T);z.shadowIntensity=N.intensity,z.shadowBias=N.bias,z.shadowNormalBias=N.normalBias,z.shadowRadius=N.radius,z.shadowMapSize=N.mapSize,n.directionalShadow[d]=z,n.directionalShadowMap[d]=F,n.directionalShadowMatrix[d]=T.shadow.matrix,I++}n.directional[d]=G,d++}else if(T.isSpotLight){let G=t.get(T);G.position.setFromMatrixPosition(T.matrixWorld),G.color.copy(w).multiplyScalar(C),G.distance=D,G.coneCos=Math.cos(T.angle),G.penumbraCos=Math.cos(T.angle*(1-T.penumbra)),G.decay=T.decay,n.spot[M]=G;let N=T.shadow;if(T.map&&(n.spotLightMap[E]=T.map,E++,N.updateMatrices(T),T.castShadow&&H++),n.spotLightMatrix[M]=N.matrix,T.castShadow){let z=e.get(T);z.shadowIntensity=N.intensity,z.shadowBias=N.bias,z.shadowNormalBias=N.normalBias,z.shadowRadius=N.radius,z.shadowMapSize=N.mapSize,n.spotShadow[M]=z,n.spotShadowMap[M]=F,_++}M++}else if(T.isRectAreaLight){let G=t.get(T);G.color.copy(w).multiplyScalar(C),G.halfWidth.set(T.width*.5,0,0),G.halfHeight.set(0,T.height*.5,0),n.rectArea[A]=G,A++}else if(T.isPointLight){let G=t.get(T);if(G.color.copy(T.color).multiplyScalar(T.intensity),G.distance=T.distance,G.decay=T.decay,T.castShadow){let N=T.shadow,z=e.get(T);z.shadowIntensity=N.intensity,z.shadowBias=N.bias,z.shadowNormalBias=N.normalBias,z.shadowRadius=N.radius,z.shadowMapSize=N.mapSize,z.shadowCameraNear=N.camera.near,z.shadowCameraFar=N.camera.far,n.pointShadow[f]=z,n.pointShadowMap[f]=F,n.pointShadowMatrix[f]=T.shadow.matrix,S++}n.point[f]=G,f++}else if(T.isHemisphereLight){let G=t.get(T);G.skyColor.copy(T.color).multiplyScalar(C),G.groundColor.copy(T.groundColor).multiplyScalar(C),n.hemi[v]=G,v++}}A>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=Pt.LTC_FLOAT_1,n.rectAreaLTC2=Pt.LTC_FLOAT_2):(n.rectAreaLTC1=Pt.LTC_HALF_1,n.rectAreaLTC2=Pt.LTC_HALF_2)),n.ambient[0]=h,n.ambient[1]=p,n.ambient[2]=u;let O=n.hash;(O.sunLength!==m||O.directionalLength!==d||O.pointLength!==f||O.spotLength!==M||O.rectAreaLength!==A||O.hemiLength!==v||O.numSunShadows!==g||O.numDirectionalShadows!==I||O.numPointShadows!==S||O.numSpotShadows!==_||O.numSpotMaps!==E)&&(n.sun.length=m,n.directional.length=d,n.spot.length=M,n.rectArea.length=A,n.point.length=f,n.hemi.length=v,n.sunShadow.length=g,n.sunShadowMap.length=g,n.sunShadowMatrix.length=x,n.sunShadowCascade.length=x,n.directionalShadow.length=I,n.directionalShadowMap.length=I,n.directionalShadowMatrix.length=I,n.pointShadow.length=S,n.pointShadowMap.length=S,n.pointShadowMatrix.length=S,n.spotShadow.length=_,n.spotShadowMap.length=_,n.spotLightMatrix.length=_+E-H,n.spotLightMap.length=E,n.numSpotLightShadowsWithMaps=H,O.sunLength=m,O.directionalLength=d,O.pointLength=f,O.spotLength=M,O.rectAreaLength=A,O.hemiLength=v,O.numSunShadows=g,O.numDirectionalShadows=I,O.numPointShadows=S,O.numSpotShadows=_,O.numSpotMaps=E,n.version=k0++)}function c(l,h){let p=0,u=0,m=0,g=0,x=0,d=0,f=h.matrixWorldInverse;for(let M=0,A=l.length;M<A;M++){let v=l[M];if(v.isSunLight){let I=n.sun[p];I.direction.setFromMatrixPosition(v.matrixWorld),I.direction.transformDirection(f),p++}else if(v.isDirectionalLight){let I=n.directional[u];I.direction.setFromMatrixPosition(v.matrixWorld),s.setFromMatrixPosition(v.target.matrixWorld),I.direction.sub(s),I.direction.transformDirection(f),u++}else if(v.isSpotLight){let I=n.spot[g];I.position.setFromMatrixPosition(v.matrixWorld),I.position.applyMatrix4(f),I.direction.setFromMatrixPosition(v.matrixWorld),s.setFromMatrixPosition(v.target.matrixWorld),I.direction.sub(s),I.direction.transformDirection(f),g++}else if(v.isRectAreaLight){let I=n.rectArea[x];I.position.setFromMatrixPosition(v.matrixWorld),I.position.applyMatrix4(f),a.identity(),r.copy(v.matrixWorld),r.premultiply(f),a.extractRotation(r),I.halfWidth.set(v.width*.5,0,0),I.halfHeight.set(0,v.height*.5,0),I.halfWidth.applyMatrix4(a),I.halfHeight.applyMatrix4(a),x++}else if(v.isPointLight){let I=n.point[m];I.position.setFromMatrixPosition(v.matrixWorld),I.position.applyMatrix4(f),m++}else if(v.isHemisphereLight){let I=n.hemi[d];I.direction.setFromMatrixPosition(v.matrixWorld),I.direction.transformDirection(f),d++}}}return{setup:o,setupView:c,state:n}}function tu(i){let t=new H0(i),e=[],n=[],s=[];function r(p){h.camera=p,e.length=0,n.length=0,s.length=0}function a(p){p.isLightProbeGrid?s.push(p):e.push(p)}function o(p){n.push(p)}function c(){t.setup(e),s.sort((p,u)=>p.priority-u.priority||p.id-u.id)}function l(p){t.setupView(e,p)}let h={lightsArray:e,shadowsArray:n,lightProbeGridArray:s,camera:null,lights:t,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:h,setupLights:c,setupLightsView:l,pushLight:a,pushShadow:o}}function W0(i){let t=new WeakMap;function e(s,r=0){let a=t.get(s),o;return a===void 0?(o=new tu(i),t.set(s,[o])):r>=a.length?(o=new tu(i),a.push(o)):o=a[r],o}function n(){t=new WeakMap}return{get:e,dispose:n}}var q0=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,X0=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,Y0=[new J(1,0,0),new J(-1,0,0),new J(0,1,0),new J(0,-1,0),new J(0,0,1),new J(0,0,-1)],Z0=[new J(0,-1,0),new J(0,-1,0),new J(0,0,1),new J(0,0,-1),new J(0,-1,0),new J(0,-1,0)],eu=new Ce,ur=new J,Xc=new J;function J0(i,t,e){let n=new bi,s=new he,r=new he,a=new Re,o=new va,c=new Ma,l={},h=e.maxTextureSize,p={[On]:Je,[Je]:On,[hn]:hn},u=new Zn({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new he},radius:{value:4}},vertexShader:q0,fragmentShader:X0}),m=u.clone();m.defines.HORIZONTAL_PASS=1;let g=new wn;g.setAttribute("position",new Ye(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let x=new jt(g,u),d=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Gi;let f=this.type;this.render=function(S,_,E){if(d.enabled===!1||d.autoUpdate===!1&&d.needsUpdate===!1||S.length===0)return;this.type===$l&&(Qt("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=Gi);let H=i.getRenderTarget(),O=i.getActiveCubeFace(),U=i.getActiveMipmapLevel(),R=i.state;R.setBlending(ki),R.buffers.depth.getReversed()===!0?R.buffers.color.setClear(0,0,0,0):R.buffers.color.setClear(1,1,1,1),R.buffers.depth.setTest(!0),R.setScissorTest(!1);let T=f!==this.type;T&&_.traverse(function(w){w.material&&(Array.isArray(w.material)?w.material.forEach(C=>C.needsUpdate=!0):w.material.needsUpdate=!0)});for(let w=0,C=S.length;w<C;w++){let D=S[w],F=D.shadow;if(F===void 0){Qt("WebGLShadowMap:",D,"has no shadow.");continue}if(F.autoUpdate===!1&&F.needsUpdate===!1)continue;s.copy(F.mapSize);let G=F.getFrameExtents();s.multiply(G),r.copy(F.mapSize),(s.x>h||s.y>h)&&(s.x>h&&(r.x=Math.floor(h/G.x),s.x=r.x*G.x,F.mapSize.x=r.x),s.y>h&&(r.y=Math.floor(h/G.y),s.y=r.y*G.y,F.mapSize.y=r.y));let N=i.state.buffers.depth.getReversed();if(F.camera._reversedDepth=N,F.map===null||T===!0){if(F.map!==null&&(F.map.depthTexture!==null&&(F.map.depthTexture.dispose(),F.map.depthTexture=null),F.map.dispose()),this.type===vs){if(D.isPointLight){Qt("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}F.map=new gn(s.x,s.y,{format:Ei,type:zn,minFilter:Ve,magFilter:Ve,generateMipmaps:!1}),F.map.texture.name=D.name+".shadowMap",F.map.depthTexture=new ai(s.x,s.y,An),F.map.depthTexture.name=D.name+".shadowMapDepth",F.map.depthTexture.format=Xn,F.map.depthTexture.compareFunction=null,F.map.depthTexture.minFilter=Ne,F.map.depthTexture.magFilter=Ne}else D.isPointLight?(F.map=new dr(s.x),F.map.depthTexture=new Ys(s.x,Bn)):(F.map=new gn(s.x,s.y),F.map.depthTexture=new ai(s.x,s.y,Bn)),F.map.depthTexture.name=D.name+".shadowMap",F.map.depthTexture.format=Xn,this.type===Gi?(F.map.depthTexture.compareFunction=N?Fc:Uc,F.map.depthTexture.minFilter=Ve,F.map.depthTexture.magFilter=Ve):(F.map.depthTexture.compareFunction=null,F.map.depthTexture.minFilter=Ne,F.map.depthTexture.magFilter=Ne);F.camera.updateProjectionMatrix()}F.map.isWebGLCubeRenderTarget!==!0&&(F.map.width!==s.x||F.map.height!==s.y)&&F.map.setSize(s.x,s.y);let z=F.map.isWebGLCubeRenderTarget?6:F.getViewportCount();D.isPointLight!==!0&&F.updateMatrices(D,E);let X=(F.camera.layers.mask&4294967294)!==0?F.camera.layers:E.layers;for(let V=0;V<z;V++){let Q=F.getCamera(V);if(D.isPointLight){let k=F.camera,q=F.matrix,et=D.distance||k.far;et!==k.far&&(k.far=et,k.updateProjectionMatrix()),ur.setFromMatrixPosition(D.matrixWorld),k.position.copy(ur),Xc.copy(k.position),Xc.add(Y0[V]),k.up.copy(Z0[V]),k.lookAt(Xc),k.updateMatrixWorld(),q.makeTranslation(-ur.x,-ur.y,-ur.z),eu.multiplyMatrices(k.projectionMatrix,k.matrixWorldInverse),F._frustum.setFromProjectionMatrix(eu,k.coordinateSystem,k.reversedDepth)}if(F.map.isWebGLCubeRenderTarget)i.setRenderTarget(F.map,V),i.clear();else{V===0&&(i.setRenderTarget(F.map),i.clear());let k=F.getViewport(V);a.set(r.x*k.x,r.y*k.y,r.x*k.z,r.y*k.w),R.viewport(a)}n=F.getFrustum(V),v(_,E,Q,D,X,this.type)}F.isPointLightShadow!==!0&&this.type===vs&&M(F,E),F.needsUpdate=!1}f=this.type,d.needsUpdate=!1,i.setRenderTarget(H,O,U)};function M(S,_){let E=t.update(x);u.defines.VSM_SAMPLES!==S.blurSamples&&(u.defines.VSM_SAMPLES=S.blurSamples,m.defines.VSM_SAMPLES=S.blurSamples,u.needsUpdate=!0,m.needsUpdate=!0),S.mapPass===null?S.mapPass=new gn(s.x,s.y,{format:Ei,type:zn}):(S.mapPass.width!==S.map.width||S.mapPass.height!==S.map.height)&&S.mapPass.setSize(S.map.width,S.map.height),u.uniforms.shadow_pass.value=S.map.depthTexture,u.uniforms.resolution.value.set(S.map.width,S.map.height),u.uniforms.radius.value=S.radius,i.setRenderTarget(S.mapPass),i.clear(),i.renderBufferDirect(_,null,E,u,x,null),m.uniforms.shadow_pass.value=S.mapPass.texture,m.uniforms.resolution.value.set(S.map.width,S.map.height),m.uniforms.radius.value=S.radius,i.setRenderTarget(S.map),i.clear(),i.renderBufferDirect(_,null,E,m,x,null)}function A(S,_,E,H){let O=null,U=E.isPointLight===!0?S.customDistanceMaterial:S.customDepthMaterial;if(U!==void 0)O=U;else if(O=E.isPointLight===!0?c:o,i.localClippingEnabled&&_.clipShadows===!0&&Array.isArray(_.clippingPlanes)&&_.clippingPlanes.length!==0||_.displacementMap&&_.displacementScale!==0||_.alphaMap&&_.alphaTest>0||_.map&&_.alphaTest>0||_.alphaToCoverage===!0){let R=O.uuid,T=_.uuid,w=l[R];w===void 0&&(w={},l[R]=w);let C=w[T];C===void 0&&(C=O.clone(),w[T]=C,_.addEventListener("dispose",I)),O=C}if(O.visible=_.visible,O.wireframe=_.wireframe,H===vs?O.side=_.shadowSide!==null?_.shadowSide:_.side:O.side=_.shadowSide!==null?_.shadowSide:p[_.side],O.alphaMap=_.alphaMap,O.alphaTest=_.alphaToCoverage===!0?.5:_.alphaTest,O.map=_.map,O.clipShadows=_.clipShadows,O.clippingPlanes=_.clippingPlanes,O.clipIntersection=_.clipIntersection,O.displacementMap=_.displacementMap,O.displacementScale=_.displacementScale,O.displacementBias=_.displacementBias,O.wireframeLinewidth=_.wireframeLinewidth,O.linewidth=_.linewidth,E.isPointLight===!0&&O.isMeshDistanceMaterial===!0){let R=i.properties.get(O);R.light=E}return O}function v(S,_,E,H,O,U){if(S.visible===!1)return;if(S.layers.test(O)&&(S.isMesh||S.isLine||S.isPoints)&&(S.castShadow||S.receiveShadow&&U===vs)&&(!S.frustumCulled||S.intersectsFrustum(n))){S.modelViewMatrix.multiplyMatrices(E.matrixWorldInverse,S.matrixWorld);let w=t.update(S),C=S.material;if(Array.isArray(C)){let D=w.groups;for(let F=0,G=D.length;F<G;F++){let N=D[F],z=C[N.materialIndex];if(z&&z.visible){let X=A(S,z,H,U);S.onBeforeShadow(i,S,_,E,w,X,N),i.renderBufferDirect(E,null,w,X,S,N),S.onAfterShadow(i,S,_,E,w,X,N)}}}else if(C.visible){let D=A(S,C,H,U);S.onBeforeShadow(i,S,_,E,w,D,null),i.renderBufferDirect(E,null,w,D,S,null),S.onAfterShadow(i,S,_,E,w,D,null)}}let T=S.children;for(let w=0,C=T.length;w<C;w++)v(T[w],_,E,H,O,U)}function I(S){S.target.removeEventListener("dispose",I);for(let E in l){let H=l[E],O=S.target.uuid;O in H&&(H[O].dispose(),delete H[O])}}}function $0(i,t){function e(){let B=!1,j=new Re,rt=null,mt=new Re(0,0,0,0);return{setMask:function(St){rt!==St&&!B&&(i.colorMask(St,St,St,St),rt=St)},setLocked:function(St){B=St},setClear:function(St,At,qt,lt,$t){$t===!0&&(St*=lt,At*=lt,qt*=lt),j.set(St,At,qt,lt),mt.equals(j)===!1&&(i.clearColor(St,At,qt,lt),mt.copy(j))},reset:function(){B=!1,rt=null,mt.set(-1,0,0,0)}}}function n(){let B=!1,j=!1,rt=null,mt=null,St=null;return{setReversed:function(At){if(j!==At){let qt=t.get("EXT_clip_control");At?qt.clipControlEXT(qt.LOWER_LEFT_EXT,qt.ZERO_TO_ONE_EXT):qt.clipControlEXT(qt.LOWER_LEFT_EXT,qt.NEGATIVE_ONE_TO_ONE_EXT),j=At;let lt=St;St=null,this.setClear(lt)}},getReversed:function(){return j},setTest:function(At){At?nt(i.DEPTH_TEST):ut(i.DEPTH_TEST)},setMask:function(At){rt!==At&&!B&&(i.depthMask(At),rt=At)},setFunc:function(At){if(j&&(At=Ih[At]),mt!==At){switch(At){case na:i.depthFunc(i.NEVER);break;case ia:i.depthFunc(i.ALWAYS);break;case sa:i.depthFunc(i.LESS);break;case hs:i.depthFunc(i.LEQUAL);break;case ra:i.depthFunc(i.EQUAL);break;case aa:i.depthFunc(i.GEQUAL);break;case oa:i.depthFunc(i.GREATER);break;case ca:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}mt=At}},setLocked:function(At){B=At},setClear:function(At){St!==At&&(St=At,j&&(At=1-At),i.clearDepth(At))},reset:function(){B=!1,rt=null,mt=null,St=null,j=!1}}}function s(){let B=!1,j=null,rt=null,mt=null,St=null,At=null,qt=null,lt=null,$t=null;return{setTest:function(zt){B||(zt?nt(i.STENCIL_TEST):ut(i.STENCIL_TEST))},setMask:function(zt){j!==zt&&!B&&(i.stencilMask(zt),j=zt)},setFunc:function(zt,It,oe){(rt!==zt||mt!==It||St!==oe)&&(i.stencilFunc(zt,It,oe),rt=zt,mt=It,St=oe)},setOp:function(zt,It,oe){(At!==zt||qt!==It||lt!==oe)&&(i.stencilOp(zt,It,oe),At=zt,qt=It,lt=oe)},setLocked:function(zt){B=zt},setClear:function(zt){$t!==zt&&(i.clearStencil(zt),$t=zt)},reset:function(){B=!1,j=null,rt=null,mt=null,St=null,At=null,qt=null,lt=null,$t=null}}}let r=new e,a=new n,o=new s,c={},l=new WeakMap,h={},p={},u={},m=new WeakMap,g=[],x=null,d=!1,f=null,M=null,A=null,v=null,I=null,S=null,_=null,E=new ne(0,0,0),H=0,O=!1,U=null,R=null,T=null,w=null,C=null,D=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),F=!1,G=0,N=i.getParameter(i.VERSION);N.indexOf("WebGL")!==-1?(G=parseFloat(/^WebGL (\d)/.exec(N)[1]),F=G>=1):N.indexOf("OpenGL ES")!==-1&&(G=parseFloat(/^OpenGL ES (\d)/.exec(N)[1]),F=G>=2);let z=null,X={},V=i.getParameter(i.SCISSOR_BOX),Q=i.getParameter(i.VIEWPORT),k=new Re().fromArray(V),q=new Re().fromArray(Q);function et(B,j,rt,mt){let St=new Uint8Array(4),At=i.createTexture();i.bindTexture(B,At),i.texParameteri(B,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(B,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let qt=0;qt<rt;qt++)B===i.TEXTURE_3D||B===i.TEXTURE_2D_ARRAY?i.texImage3D(j,0,i.RGBA,1,1,mt,0,i.RGBA,i.UNSIGNED_BYTE,St):i.texImage2D(j+qt,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,St);return At}let st={};st[i.TEXTURE_2D]=et(i.TEXTURE_2D,i.TEXTURE_2D,1),st[i.TEXTURE_CUBE_MAP]=et(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),st[i.TEXTURE_2D_ARRAY]=et(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),st[i.TEXTURE_3D]=et(i.TEXTURE_3D,i.TEXTURE_3D,1,1),r.setClear(0,0,0,1),a.setClear(1),o.setClear(0),nt(i.DEPTH_TEST),a.setFunc(hs),Wt(!1),be(dc),nt(i.CULL_FACE),Ot(ki);function nt(B){h[B]!==!0&&(i.enable(B),h[B]=!0)}function ut(B){h[B]!==!1&&(i.disable(B),h[B]=!1)}function _t(B,j){return B===i.FRAMEBUFFER?u[i.DRAW_FRAMEBUFFER]===j&&u[i.READ_FRAMEBUFFER]===j?!1:(i.bindFramebuffer(i.FRAMEBUFFER,j),u[i.DRAW_FRAMEBUFFER]=j,u[i.READ_FRAMEBUFFER]=j,!0):u[B]===j?!1:(i.bindFramebuffer(B,j),u[B]=j,!0)}function ot(B){return B===i.FRAMEBUFFER&&(B=i.DRAW_FRAMEBUFFER),u[B]||null}function Mt(B,j){let rt=g,mt=!1;if(B){rt=m.get(j),rt===void 0&&(rt=[],m.set(j,rt));let St=B.textures;if(rt.length!==St.length||rt[0]!==i.COLOR_ATTACHMENT0){for(let At=0,qt=St.length;At<qt;At++)rt[At]=i.COLOR_ATTACHMENT0+At;rt.length=St.length,mt=!0}}else rt[0]!==i.BACK&&(rt[0]=i.BACK,mt=!0);mt&&i.drawBuffers(rt)}function Rt(B){return x!==B?(i.useProgram(B),x=B,!0):!1}let pt={[Vi]:i.FUNC_ADD,[Ql]:i.FUNC_SUBTRACT,[jl]:i.FUNC_REVERSE_SUBTRACT};pt[th]=i.MIN,pt[eh]=i.MAX;let wt={[nh]:i.ZERO,[ih]:i.ONE,[sh]:i.SRC_COLOR,[_c]:i.SRC_ALPHA,[hh]:i.SRC_ALPHA_SATURATE,[ch]:i.DST_COLOR,[ah]:i.DST_ALPHA,[rh]:i.ONE_MINUS_SRC_COLOR,[xc]:i.ONE_MINUS_SRC_ALPHA,[lh]:i.ONE_MINUS_DST_COLOR,[oh]:i.ONE_MINUS_DST_ALPHA,[uh]:i.CONSTANT_COLOR,[fh]:i.ONE_MINUS_CONSTANT_COLOR,[dh]:i.CONSTANT_ALPHA,[ph]:i.ONE_MINUS_CONSTANT_ALPHA};function Ot(B,j,rt,mt,St,At,qt,lt,$t,zt){if(B===ki){d===!0&&(ut(i.BLEND),d=!1);return}if(d===!1&&(nt(i.BLEND),d=!0),B!==Kl){if(B!==f||zt!==O){if((M!==Vi||I!==Vi)&&(i.blendEquation(i.FUNC_ADD),M=Vi,I=Vi),zt)switch(B){case Ms:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case pc:i.blendFunc(i.ONE,i.ONE);break;case mc:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case gc:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:Jt("WebGLState: Invalid blending: ",B);break}else switch(B){case Ms:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case pc:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case mc:Jt("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case gc:Jt("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:Jt("WebGLState: Invalid blending: ",B);break}A=null,v=null,S=null,_=null,E.set(0,0,0),H=0,f=B,O=zt}return}St=St||j,At=At||rt,qt=qt||mt,(j!==M||St!==I)&&(i.blendEquationSeparate(pt[j],pt[St]),M=j,I=St),(rt!==A||mt!==v||At!==S||qt!==_)&&(i.blendFuncSeparate(wt[rt],wt[mt],wt[At],wt[qt]),A=rt,v=mt,S=At,_=qt),(lt.equals(E)===!1||$t!==H)&&(i.blendColor(lt.r,lt.g,lt.b,$t),E.copy(lt),H=$t),f=B,O=!1}function se(B,j){B.side===hn?ut(i.CULL_FACE):nt(i.CULL_FACE);let rt=B.side===Je;j&&(rt=!rt),Wt(rt),B.blending===Ms&&B.transparent===!1?Ot(ki):Ot(B.blending,B.blendEquation,B.blendSrc,B.blendDst,B.blendEquationAlpha,B.blendSrcAlpha,B.blendDstAlpha,B.blendColor,B.blendAlpha,B.premultipliedAlpha),a.setFunc(B.depthFunc),a.setTest(B.depthTest),a.setMask(B.depthWrite),r.setMask(B.colorWrite);let mt=B.stencilWrite;o.setTest(mt),mt&&(o.setMask(B.stencilWriteMask),o.setFunc(B.stencilFunc,B.stencilRef,B.stencilFuncMask),o.setOp(B.stencilFail,B.stencilZFail,B.stencilZPass)),ge(B.polygonOffset,B.polygonOffsetFactor,B.polygonOffsetUnits),B.alphaToCoverage===!0?nt(i.SAMPLE_ALPHA_TO_COVERAGE):ut(i.SAMPLE_ALPHA_TO_COVERAGE)}function Wt(B){U!==B&&(B?i.frontFace(i.CW):i.frontFace(i.CCW),U=B)}function be(B){B!==Zl?(nt(i.CULL_FACE),B!==R&&(B===dc?i.cullFace(i.BACK):B===Jl?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):ut(i.CULL_FACE),R=B}function Me(B){B!==T&&(F&&i.lineWidth(B),T=B)}function ge(B,j,rt){B?(nt(i.POLYGON_OFFSET_FILL),(w!==j||C!==rt)&&(w=j,C=rt,a.getReversed()&&(j=-j,rt=-rt),i.polygonOffset(j,rt))):ut(i.POLYGON_OFFSET_FILL)}function Te(B){B?nt(i.SCISSOR_TEST):ut(i.SCISSOR_TEST)}function Yt(B){B===void 0&&(B=i.TEXTURE0+D-1),z!==B&&(i.activeTexture(B),z=B)}function L(B,j,rt){rt===void 0&&(z===null?rt=i.TEXTURE0+D-1:rt=z);let mt=X[rt];mt===void 0&&(mt={type:void 0,texture:void 0},X[rt]=mt),(mt.type!==B||mt.texture!==j)&&(z!==rt&&(i.activeTexture(rt),z=rt),i.bindTexture(B,j||st[B]),mt.type=B,mt.texture=j)}function Tt(){let B=X[z];B!==void 0&&B.type!==void 0&&(i.bindTexture(B.type,null),B.type=void 0,B.texture=void 0)}function Dt(){try{i.compressedTexImage2D(...arguments)}catch(B){Jt("WebGLState:",B)}}function xt(){try{i.compressedTexImage3D(...arguments)}catch(B){Jt("WebGLState:",B)}}function ct(){try{i.texSubImage2D(...arguments)}catch(B){Jt("WebGLState:",B)}}function ue(){try{i.texSubImage3D(...arguments)}catch(B){Jt("WebGLState:",B)}}function Bt(){try{i.compressedTexSubImage2D(...arguments)}catch(B){Jt("WebGLState:",B)}}function Zt(){try{i.compressedTexSubImage3D(...arguments)}catch(B){Jt("WebGLState:",B)}}function P(){try{i.texStorage2D(...arguments)}catch(B){Jt("WebGLState:",B)}}function y(){try{i.texStorage3D(...arguments)}catch(B){Jt("WebGLState:",B)}}function Y(){try{i.texImage2D(...arguments)}catch(B){Jt("WebGLState:",B)}}function ht(){try{i.texImage3D(...arguments)}catch(B){Jt("WebGLState:",B)}}function at(B){return p[B]!==void 0?p[B]:i.getParameter(B)}function yt(B,j){p[B]!==j&&(i.pixelStorei(B,j),p[B]=j)}function ft(B){k.equals(B)===!1&&(i.scissor(B.x,B.y,B.z,B.w),k.copy(B))}function K(B){q.equals(B)===!1&&(i.viewport(B.x,B.y,B.z,B.w),q.copy(B))}function it(B,j){let rt=l.get(j);rt===void 0&&(rt=new WeakMap,l.set(j,rt));let mt=rt.get(B);mt===void 0&&(mt=i.getUniformBlockIndex(j,B.name),i.uniformBlockBinding(j,mt,mt),rt.set(B,mt))}function vt(B,j,rt){let St=l.get(j).get(B);c[St]!==rt&&(i.bindBufferBase(i.UNIFORM_BUFFER,St,rt),c[St]=rt)}function bt(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),a.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),h={},p={},z=null,X={},u={},c={},m=new WeakMap,g=[],x=null,d=!1,f=null,M=null,A=null,v=null,I=null,S=null,_=null,E=new ne(0,0,0),H=0,O=!1,U=null,R=null,T=null,w=null,C=null,k.set(0,0,i.canvas.width,i.canvas.height),q.set(0,0,i.canvas.width,i.canvas.height),r.reset(),a.reset(),o.reset()}return{buffers:{color:r,depth:a,stencil:o},enable:nt,disable:ut,bindFramebuffer:_t,getBoundFramebuffer:ot,drawBuffers:Mt,useProgram:Rt,setBlending:Ot,setMaterial:se,setFlipSided:Wt,setCullFace:be,setLineWidth:Me,setPolygonOffset:ge,setScissorTest:Te,activeTexture:Yt,bindTexture:L,unbindTexture:Tt,compressedTexImage2D:Dt,compressedTexImage3D:xt,texImage2D:Y,texImage3D:ht,pixelStorei:yt,getParameter:at,updateUBOMapping:it,uniformBlockBinding:vt,texStorage2D:P,texStorage3D:y,texSubImage2D:ct,texSubImage3D:ue,compressedTexSubImage2D:Bt,compressedTexSubImage3D:Zt,scissor:ft,viewport:K,reset:bt}}function K0(i,t,e,n,s,r,a){let o=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,c=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),l=new he,h=new WeakMap,p=new Set,u,m=new WeakMap,g=new Set,x=new FinalizationRegistry(P=>g.delete(P)),d=!1;try{d=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function f(P,y){return d?new OffscreenCanvas(P,y):zs("canvas")}function M(P,y,Y){let ht=1,at=Zt(P);if((at.width>Y||at.height>Y)&&(ht=Y/Math.max(at.width,at.height)),ht<1)if(typeof HTMLImageElement<"u"&&P instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&P instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&P instanceof ImageBitmap||typeof VideoFrame<"u"&&P instanceof VideoFrame){let yt=Math.floor(ht*at.width),ft=Math.floor(ht*at.height);u===void 0&&(u=f(yt,ft));let K=y?f(yt,ft):u;return K.width=yt,K.height=ft,K.getContext("2d").drawImage(P,0,0,yt,ft),Qt("WebGLRenderer: Texture has been resized from ("+at.width+"x"+at.height+") to ("+yt+"x"+ft+")."),K}else return"data"in P&&Qt("WebGLRenderer: Image in DataTexture is too big ("+at.width+"x"+at.height+")."),P;return P}function A(P){return P.type===An&&(t.has("OES_texture_float_linear")===!1||t.has("EXT_color_buffer_float")===!1)?!1:P.generateMipmaps}function v(P){i.generateMipmap(P)}function I(P){return P.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:P.isWebGL3DRenderTarget?i.TEXTURE_3D:P.isWebGLArrayRenderTarget||P.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function S(P,y,Y,ht,at,yt=!1){if(P!==null){if(i[P]!==void 0)return i[P];Qt("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+P+"'")}let ft;ht&&(ft=t.get("EXT_texture_norm16"),ft||Qt("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let K=y;if(y===i.RED&&(Y===i.FLOAT&&(K=i.R32F),Y===i.HALF_FLOAT&&(K=i.R16F),Y===i.UNSIGNED_BYTE&&(K=i.R8),Y===i.UNSIGNED_SHORT&&ft&&(K=ft.R16_EXT),Y===i.SHORT&&ft&&(K=ft.R16_SNORM_EXT)),y===i.RED_INTEGER&&(Y===i.UNSIGNED_BYTE&&(K=i.R8UI),Y===i.UNSIGNED_SHORT&&(K=i.R16UI),Y===i.UNSIGNED_INT&&(K=i.R32UI),Y===i.BYTE&&(K=i.R8I),Y===i.SHORT&&(K=i.R16I),Y===i.INT&&(K=i.R32I)),y===i.RG&&(Y===i.FLOAT&&(K=i.RG32F),Y===i.HALF_FLOAT&&(K=i.RG16F),Y===i.UNSIGNED_BYTE&&(K=i.RG8),Y===i.UNSIGNED_SHORT&&ft&&(K=ft.RG16_EXT),Y===i.SHORT&&ft&&(K=ft.RG16_SNORM_EXT)),y===i.RG_INTEGER&&(Y===i.UNSIGNED_BYTE&&(K=i.RG8UI),Y===i.UNSIGNED_SHORT&&(K=i.RG16UI),Y===i.UNSIGNED_INT&&(K=i.RG32UI),Y===i.BYTE&&(K=i.RG8I),Y===i.SHORT&&(K=i.RG16I),Y===i.INT&&(K=i.RG32I)),y===i.RGB_INTEGER&&(Y===i.UNSIGNED_BYTE&&(K=i.RGB8UI),Y===i.UNSIGNED_SHORT&&(K=i.RGB16UI),Y===i.UNSIGNED_INT&&(K=i.RGB32UI),Y===i.BYTE&&(K=i.RGB8I),Y===i.SHORT&&(K=i.RGB16I),Y===i.INT&&(K=i.RGB32I)),y===i.RGBA_INTEGER&&(Y===i.UNSIGNED_BYTE&&(K=i.RGBA8UI),Y===i.UNSIGNED_SHORT&&(K=i.RGBA16UI),Y===i.UNSIGNED_INT&&(K=i.RGBA32UI),Y===i.BYTE&&(K=i.RGBA8I),Y===i.SHORT&&(K=i.RGBA16I),Y===i.INT&&(K=i.RGBA32I)),y===i.RGB&&(Y===i.UNSIGNED_SHORT&&ft&&(K=ft.RGB16_EXT),Y===i.SHORT&&ft&&(K=ft.RGB16_SNORM_EXT),Y===i.UNSIGNED_INT_5_9_9_9_REV&&(K=i.RGB9_E5),Y===i.UNSIGNED_INT_10F_11F_11F_REV&&(K=i.R11F_G11F_B10F)),y===i.RGBA){let it=yt?Bs:xe.getTransfer(at);Y===i.FLOAT&&(K=i.RGBA32F),Y===i.HALF_FLOAT&&(K=i.RGBA16F),Y===i.UNSIGNED_BYTE&&(K=it===we?i.SRGB8_ALPHA8:i.RGBA8),Y===i.UNSIGNED_SHORT&&ft&&(K=ft.RGBA16_EXT),Y===i.SHORT&&ft&&(K=ft.RGBA16_SNORM_EXT),Y===i.UNSIGNED_SHORT_4_4_4_4&&(K=i.RGBA4),Y===i.UNSIGNED_SHORT_5_5_5_1&&(K=i.RGB5_A1)}return(K===i.R16F||K===i.R32F||K===i.RG16F||K===i.RG32F||K===i.RGBA16F||K===i.RGBA32F)&&t.get("EXT_color_buffer_float"),K}function _(P,y){let Y;return P?y===null||y===Bn||y===Hi?Y=i.DEPTH24_STENCIL8:y===An?Y=i.DEPTH32F_STENCIL8:y===ys&&(Y=i.DEPTH24_STENCIL8,Qt("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):y===null||y===Bn||y===Hi?Y=i.DEPTH_COMPONENT24:y===An?Y=i.DEPTH_COMPONENT32F:y===ys&&(Y=i.DEPTH_COMPONENT16),Y}function E(P,y){return A(P)===!0||P.isFramebufferTexture&&P.minFilter!==Ne&&P.minFilter!==Ve?Math.log2(Math.max(y.width,y.height))+1:P.mipmaps.length>0?P.mipmaps.length:P.isCompressedTexture&&Array.isArray(P.image)?y.mipmaps.length:1}function H(P){let y=new WeakRef(P);n.get(P).__ref=y,g.add(y),x.register(P,y,y)}function O(P){let y=n.get(P).__ref;y!==void 0&&(g.delete(y),x.unregister(y))}function U(P){T(P.target)}function R(P){w(P.target)}function T(P){P.removeEventListener("dispose",U),O(P),D(P),P.isVideoTexture&&h.delete(P),P.isHTMLTexture&&p.delete(P)}function w(P){P.removeEventListener("dispose",R),O(P),G(P)}function C(){for(let P of g){let y=P.deref();y!==void 0&&(y.isRenderTarget===!0?w(y):T(y))}g.clear(),p.clear()}function D(P){let y=n.get(P);if(y.__webglInit===void 0)return;let Y=P.source,ht=m.get(Y);if(ht){let at=ht[y.__cacheKey];at.usedTimes--,at.usedTimes===0&&F(P),Object.keys(ht).length===0&&m.delete(Y)}n.remove(P)}function F(P){let y=n.get(P);i.deleteTexture(y.__webglTexture);let Y=P.source,ht=m.get(Y);delete ht[y.__cacheKey],a.memory.textures--}function G(P){let y=n.get(P);y.__depthDisposeCallback&&y.__depthDisposeCallback();let Y=P.depthTexture;if(Y&&Y.renderTarget===P&&T(Y),P.isWebGLCubeRenderTarget)for(let at=0;at<6;at++){if(Array.isArray(y.__webglFramebuffer[at]))for(let yt=0;yt<y.__webglFramebuffer[at].length;yt++)i.deleteFramebuffer(y.__webglFramebuffer[at][yt]);else i.deleteFramebuffer(y.__webglFramebuffer[at]);y.__webglDepthbuffer&&i.deleteRenderbuffer(y.__webglDepthbuffer[at])}else{if(Array.isArray(y.__webglFramebuffer))for(let at=0;at<y.__webglFramebuffer.length;at++)i.deleteFramebuffer(y.__webglFramebuffer[at]);else i.deleteFramebuffer(y.__webglFramebuffer);if(y.__webglDepthbuffer&&i.deleteRenderbuffer(y.__webglDepthbuffer),y.__webglMultisampledFramebuffer&&i.deleteFramebuffer(y.__webglMultisampledFramebuffer),y.__webglColorRenderbuffer)for(let at=0;at<y.__webglColorRenderbuffer.length;at++)y.__webglColorRenderbuffer[at]&&i.deleteRenderbuffer(y.__webglColorRenderbuffer[at]);y.__webglDepthRenderbuffer&&i.deleteRenderbuffer(y.__webglDepthRenderbuffer)}let ht=P.textures;for(let at=0,yt=ht.length;at<yt;at++){let ft=n.get(ht[at]);ft.__webglTexture&&(i.deleteTexture(ft.__webglTexture),a.memory.textures--),n.remove(ht[at])}n.remove(P)}let N=0;function z(){N=0}function X(){return N}function V(P){N=P}function Q(){let P=N;return P>=s.maxTextures&&Qt("WebGLTextures: Trying to use "+(P+1)+" texture units while this GPU supports only "+s.maxTextures),N+=1,P}function k(P){let y=[];return y.push(P.wrapS),y.push(P.wrapT),y.push(P.wrapR||0),y.push(P.magFilter),y.push(P.minFilter),y.push(P.anisotropy),y.push(P.internalFormat),y.push(P.format),y.push(P.type),y.push(P.generateMipmaps),y.push(P.mipmapsAutoUpdate),y.push(P.premultiplyAlpha),y.push(P.flipY),y.push(P.unpackAlignment),y.push(P.colorSpace),y.join()}function q(P,y){let Y=n.get(P);if(P.isVideoTexture&&ue(P),P.isRenderTargetTexture===!1&&P.isExternalTexture!==!0&&P.version>0&&Y.__version!==P.version){let ht=P.image;if(ht===null)Qt("WebGLRenderer: Texture marked for update but no image data found.");else if(ht.complete===!1)Qt("WebGLRenderer: Texture marked for update but image is incomplete");else{Ot(Y,P,y);return}}else P.isExternalTexture&&(Y.__webglTexture=P.sourceTexture?P.sourceTexture:null);e.bindTexture(i.TEXTURE_2D,Y.__webglTexture,i.TEXTURE0+y)}function et(P,y){let Y=n.get(P);if(P.isRenderTargetTexture===!1&&P.version>0&&Y.__version!==P.version){Ot(Y,P,y);return}else P.isExternalTexture&&(Y.__webglTexture=P.sourceTexture?P.sourceTexture:null);e.bindTexture(i.TEXTURE_2D_ARRAY,Y.__webglTexture,i.TEXTURE0+y)}function st(P,y){let Y=n.get(P);if(P.isRenderTargetTexture===!1&&P.version>0&&Y.__version!==P.version){Ot(Y,P,y);return}e.bindTexture(i.TEXTURE_3D,Y.__webglTexture,i.TEXTURE0+y)}function nt(P,y){let Y=n.get(P);if(P.version>0&&Y.__version!==P.version){se(Y,P,y);return}e.bindTexture(i.TEXTURE_CUBE_MAP,Y.__webglTexture,i.TEXTURE0+y)}let ut={[xi]:i.REPEAT,[bn]:i.CLAMP_TO_EDGE,[la]:i.MIRRORED_REPEAT},_t={[Ne]:i.NEAREST,[Da]:i.NEAREST_MIPMAP_NEAREST,[Ec]:i.NEAREST_MIPMAP_LINEAR,[Ve]:i.LINEAR,[_h]:i.LINEAR_MIPMAP_NEAREST,[li]:i.LINEAR_MIPMAP_LINEAR},ot={[yh]:i.NEVER,[Oc]:i.ALWAYS,[bh]:i.LESS,[Uc]:i.LEQUAL,[Sh]:i.EQUAL,[Fc]:i.GEQUAL,[Th]:i.GREATER,[wh]:i.NOTEQUAL};function Mt(P,y){let Y=y.magFilter,ht=y.minFilter;if(y.type===An&&y.format!==Xn&&y.format!==$n&&t.has("OES_texture_float_linear")===!1&&((Y!==Ne||ht!==Ne&&ht!==Da)&&Tn("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),Y=Ne,ht=ht!==Ne&&ht!==Ve&&y.mipmaps.length>0?Da:Ne),i.texParameteri(P,i.TEXTURE_WRAP_S,ut[y.wrapS]),i.texParameteri(P,i.TEXTURE_WRAP_T,ut[y.wrapT]),(P===i.TEXTURE_3D||P===i.TEXTURE_2D_ARRAY)&&i.texParameteri(P,i.TEXTURE_WRAP_R,ut[y.wrapR]),i.texParameteri(P,i.TEXTURE_MAG_FILTER,_t[Y]),i.texParameteri(P,i.TEXTURE_MIN_FILTER,_t[ht]),y.compareFunction&&(i.texParameteri(P,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(P,i.TEXTURE_COMPARE_FUNC,ot[y.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){if(y.magFilter===Ne||y.minFilter!==Ec&&y.minFilter!==li||y.type===An&&t.has("OES_texture_float_linear")===!1)return;if(y.anisotropy>1||n.get(y).__currentAnisotropy){let at=t.get("EXT_texture_filter_anisotropic");i.texParameterf(P,at.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(y.anisotropy,s.getMaxAnisotropy())),n.get(y).__currentAnisotropy=y.anisotropy}}}function Rt(P,y){let Y=!1;P.__webglInit===void 0&&(P.__webglInit=!0,y.addEventListener("dispose",U),H(y));let ht=y.source,at=m.get(ht);at===void 0&&(at={},m.set(ht,at));let yt=k(y);if(yt!==P.__cacheKey){at[yt]===void 0&&(at[yt]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,Y=!0),at[yt].usedTimes++;let ft=at[P.__cacheKey];ft!==void 0&&(at[P.__cacheKey].usedTimes--,ft.usedTimes===0&&F(y)),P.__cacheKey=yt,P.__webglTexture=at[yt].texture}return Y}function pt(P,y,Y){return Math.floor(Math.floor(P/Y)/y)}function wt(P,y,Y,ht){let yt=P.updateRanges;if(yt.length===0)e.texSubImage2D(i.TEXTURE_2D,0,0,0,y.width,y.height,Y,ht,y.data);else{yt.sort((bt,B)=>bt.start-B.start);let ft=0;for(let bt=1;bt<yt.length;bt++){let B=yt[ft],j=yt[bt],rt=B.start+B.count,mt=pt(j.start,y.width,4),St=pt(B.start,y.width,4);j.start<=rt+1&&mt===St&&pt(j.start+j.count-1,y.width,4)===mt?B.count=Math.max(B.count,j.start+j.count-B.start):(++ft,yt[ft]=j)}yt.length=ft+1;let K=e.getParameter(i.UNPACK_ROW_LENGTH),it=e.getParameter(i.UNPACK_SKIP_PIXELS),vt=e.getParameter(i.UNPACK_SKIP_ROWS);e.pixelStorei(i.UNPACK_ROW_LENGTH,y.width);for(let bt=0,B=yt.length;bt<B;bt++){let j=yt[bt],rt=Math.floor(j.start/4),mt=Math.ceil(j.count/4),St=rt%y.width,At=Math.floor(rt/y.width),qt=mt,lt=1;e.pixelStorei(i.UNPACK_SKIP_PIXELS,St),e.pixelStorei(i.UNPACK_SKIP_ROWS,At),e.texSubImage2D(i.TEXTURE_2D,0,St,At,qt,lt,Y,ht,y.data)}P.clearUpdateRanges(),e.pixelStorei(i.UNPACK_ROW_LENGTH,K),e.pixelStorei(i.UNPACK_SKIP_PIXELS,it),e.pixelStorei(i.UNPACK_SKIP_ROWS,vt)}}function Ot(P,y,Y){let ht=i.TEXTURE_2D;(y.isDataArrayTexture||y.isCompressedArrayTexture)&&(ht=i.TEXTURE_2D_ARRAY),y.isData3DTexture&&(ht=i.TEXTURE_3D);let at=Rt(P,y),yt=y.source;e.bindTexture(ht,P.__webglTexture,i.TEXTURE0+Y);let ft=n.get(yt);if(yt.version!==ft.__version||at===!0){if(e.activeTexture(i.TEXTURE0+Y),(typeof ImageBitmap<"u"&&y.image instanceof ImageBitmap)===!1){let lt=xe.getPrimaries(xe.workingColorSpace),$t=y.colorSpace===hi?null:xe.getPrimaries(y.colorSpace),zt=y.colorSpace===hi||lt===$t?i.NONE:i.BROWSER_DEFAULT_WEBGL;e.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,y.flipY),e.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,y.premultiplyAlpha),e.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,zt)}e.pixelStorei(i.UNPACK_ALIGNMENT,y.unpackAlignment);let it=M(y.image,!1,s.maxTextureSize);it=Bt(y,it);let vt=r.convert(y.format,y.colorSpace),bt=r.convert(y.type),B=S(y.internalFormat,vt,bt,y.normalized,y.colorSpace,y.isVideoTexture);Mt(ht,y);let j,rt=y.mipmaps,mt=y.isVideoTexture!==!0,St=ft.__version===void 0||at===!0,At=yt.dataReady,qt=E(y,it);if(y.isDepthTexture)B=_(y.format===$n,y.type),St&&(mt?e.texStorage2D(i.TEXTURE_2D,1,B,it.width,it.height):e.texImage2D(i.TEXTURE_2D,0,B,it.width,it.height,0,vt,bt,null));else if(y.isDataTexture)if(rt.length>0){mt&&St&&e.texStorage2D(i.TEXTURE_2D,qt,B,rt[0].width,rt[0].height);for(let lt=0,$t=rt.length;lt<$t;lt++)j=rt[lt],mt?At&&e.texSubImage2D(i.TEXTURE_2D,lt,0,0,j.width,j.height,vt,bt,j.data):e.texImage2D(i.TEXTURE_2D,lt,B,j.width,j.height,0,vt,bt,j.data);y.generateMipmaps=!1}else mt?(St&&e.texStorage2D(i.TEXTURE_2D,qt,B,it.width,it.height),At&&wt(y,it,vt,bt)):e.texImage2D(i.TEXTURE_2D,0,B,it.width,it.height,0,vt,bt,it.data);else if(y.isCompressedTexture)if(y.isCompressedArrayTexture){mt&&St&&e.texStorage3D(i.TEXTURE_2D_ARRAY,qt,B,rt[0].width,rt[0].height,it.depth);for(let lt=0,$t=rt.length;lt<$t;lt++)if(j=rt[lt],y.format!==Gn)if(vt!==null)if(mt){if(At)if(y.layerUpdates.size>0){let zt=Wc(j.width,j.height,y.format,y.type);for(let It of y.layerUpdates){let oe=j.data.subarray(It*zt/j.data.BYTES_PER_ELEMENT,(It+1)*zt/j.data.BYTES_PER_ELEMENT);e.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,lt,0,0,It,j.width,j.height,1,vt,oe)}}else e.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,lt,0,0,0,j.width,j.height,it.depth,vt,j.data)}else e.compressedTexImage3D(i.TEXTURE_2D_ARRAY,lt,B,j.width,j.height,it.depth,0,j.data,0,0);else Qt("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else mt?At&&e.texSubImage3D(i.TEXTURE_2D_ARRAY,lt,0,0,0,j.width,j.height,it.depth,vt,bt,j.data):e.texImage3D(i.TEXTURE_2D_ARRAY,lt,B,j.width,j.height,it.depth,0,vt,bt,j.data);y.layerUpdates.size>0&&y.clearLayerUpdates()}else{mt&&St&&e.texStorage2D(i.TEXTURE_2D,qt,B,rt[0].width,rt[0].height);for(let lt=0,$t=rt.length;lt<$t;lt++)j=rt[lt],y.format!==Gn?vt!==null?mt?At&&e.compressedTexSubImage2D(i.TEXTURE_2D,lt,0,0,j.width,j.height,vt,j.data):e.compressedTexImage2D(i.TEXTURE_2D,lt,B,j.width,j.height,0,j.data):Qt("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):mt?At&&e.texSubImage2D(i.TEXTURE_2D,lt,0,0,j.width,j.height,vt,bt,j.data):e.texImage2D(i.TEXTURE_2D,lt,B,j.width,j.height,0,vt,bt,j.data)}else if(y.isDataArrayTexture)if(mt){if(St&&e.texStorage3D(i.TEXTURE_2D_ARRAY,qt,B,it.width,it.height,it.depth),At)if(y.layerUpdates.size>0){let lt=Wc(it.width,it.height,y.format,y.type);for(let $t of y.layerUpdates){let zt=it.data.subarray($t*lt/it.data.BYTES_PER_ELEMENT,($t+1)*lt/it.data.BYTES_PER_ELEMENT);e.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,$t,it.width,it.height,1,vt,bt,zt)}y.clearLayerUpdates()}else e.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,it.width,it.height,it.depth,vt,bt,it.data)}else e.texImage3D(i.TEXTURE_2D_ARRAY,0,B,it.width,it.height,it.depth,0,vt,bt,it.data);else if(y.isData3DTexture)mt?(St&&e.texStorage3D(i.TEXTURE_3D,qt,B,it.width,it.height,it.depth),At&&e.texSubImage3D(i.TEXTURE_3D,0,0,0,0,it.width,it.height,it.depth,vt,bt,it.data)):e.texImage3D(i.TEXTURE_3D,0,B,it.width,it.height,it.depth,0,vt,bt,it.data);else if(y.isFramebufferTexture){if(St)if(mt)e.texStorage2D(i.TEXTURE_2D,qt,B,it.width,it.height);else{let lt=it.width,$t=it.height;for(let zt=0;zt<qt;zt++)e.texImage2D(i.TEXTURE_2D,zt,B,lt,$t,0,vt,bt,null),lt>>=1,$t>>=1}}else if(y.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let lt=i.canvas;if(lt.getAttribute("content")!=="drawable"&&lt.setAttribute("content","drawable"),it.hasAttribute("drawable")||it.setAttribute("drawable",""),it.parentNode!==lt){lt.appendChild(it),p.add(y),lt.onpaint=oe=>{let ze=oe.changedElements;for(let Rn of p)ze.includes(Rn.image)&&(Rn.needsUpdate=!0)},lt.requestPaint();return}let $t;try{$t=lt.getElementImageDefaultSize(it)}catch(oe){if(oe.name!=="InvalidStateError")throw oe;lt.requestPaint();return}let zt=Math.ceil($t.width),It=Math.ceil($t.height);if(zt===0||It===0)return;(St||P.__width!==zt||P.__height!==It)&&(e.texImage2D(i.TEXTURE_2D,0,i.RGBA8,zt,It,0,i.RGBA,i.UNSIGNED_BYTE,null),P.__width=zt,P.__height=It),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,it,{width:zt,height:It}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(rt.length>0){if(mt&&St){let lt=Zt(rt[0]);e.texStorage2D(i.TEXTURE_2D,qt,B,lt.width,lt.height)}for(let lt=0,$t=rt.length;lt<$t;lt++)j=rt[lt],mt?At&&e.texSubImage2D(i.TEXTURE_2D,lt,0,0,vt,bt,j):e.texImage2D(i.TEXTURE_2D,lt,B,vt,bt,j);y.generateMipmaps=!1}else if(mt){if(St){let lt=Zt(it);e.texStorage2D(i.TEXTURE_2D,qt,B,lt.width,lt.height)}At&&e.texSubImage2D(i.TEXTURE_2D,0,0,0,vt,bt,it)}else e.texImage2D(i.TEXTURE_2D,0,B,vt,bt,it);A(y)&&y.mipmapsAutoUpdate===!0&&v(ht),ft.__version=yt.version,y.onUpdate&&y.onUpdate(y)}P.__version=y.version}function se(P,y,Y){if(y.image.length!==6)return;let ht=Rt(P,y),at=y.source;e.bindTexture(i.TEXTURE_CUBE_MAP,P.__webglTexture,i.TEXTURE0+Y);let yt=n.get(at);if(at.version!==yt.__version||ht===!0){e.activeTexture(i.TEXTURE0+Y);let ft=xe.getPrimaries(xe.workingColorSpace),K=y.colorSpace===hi?null:xe.getPrimaries(y.colorSpace),it=y.colorSpace===hi||ft===K?i.NONE:i.BROWSER_DEFAULT_WEBGL;e.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,y.flipY),e.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,y.premultiplyAlpha),e.pixelStorei(i.UNPACK_ALIGNMENT,y.unpackAlignment),e.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,it);let vt=y.isCompressedTexture||y.image[0].isCompressedTexture,bt=y.image[0]&&y.image[0].isDataTexture,B=[];for(let It=0;It<6;It++)!vt&&!bt?B[It]=M(y.image[It],!0,s.maxCubemapSize):B[It]=bt?y.image[It].image:y.image[It],B[It]=Bt(y,B[It]);let j=B[0],rt=r.convert(y.format,y.colorSpace),mt=r.convert(y.type),St=S(y.internalFormat,rt,mt,y.normalized,y.colorSpace),At=y.isVideoTexture!==!0,qt=yt.__version===void 0||ht===!0,lt=at.dataReady,$t=E(y,j);Mt(i.TEXTURE_CUBE_MAP,y);let zt;if(y.isDepthTexture){if(St=_(y.format===$n,y.type),qt)if(At)e.texStorage2D(i.TEXTURE_CUBE_MAP,1,St,j.width,j.height);else for(let It=0;It<6;It++)e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,St,j.width,j.height,0,rt,mt,null)}else if(vt){At&&qt&&e.texStorage2D(i.TEXTURE_CUBE_MAP,$t,St,j.width,j.height);for(let It=0;It<6;It++){zt=B[It].mipmaps;for(let oe=0;oe<zt.length;oe++){let ze=zt[oe];y.format!==Gn?rt!==null?At?lt&&e.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,oe,0,0,ze.width,ze.height,rt,ze.data):e.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,oe,St,ze.width,ze.height,0,ze.data):Qt("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,oe,0,0,ze.width,ze.height,rt,mt,ze.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,oe,St,ze.width,ze.height,0,rt,mt,ze.data)}}}else{if(zt=y.mipmaps,At&&qt){zt.length>0&&$t++;let It=Zt(B[0]);e.texStorage2D(i.TEXTURE_CUBE_MAP,$t,St,It.width,It.height)}for(let It=0;It<6;It++)if(bt){At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,0,0,B[It].width,B[It].height,rt,mt,B[It].data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,St,B[It].width,B[It].height,0,rt,mt,B[It].data);for(let oe=0;oe<zt.length;oe++){let Rn=zt[oe].image[It].image;At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,oe+1,0,0,Rn.width,Rn.height,rt,mt,Rn.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,oe+1,St,Rn.width,Rn.height,0,rt,mt,Rn.data)}}else{At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,0,0,rt,mt,B[It]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,St,rt,mt,B[It]);for(let oe=0;oe<zt.length;oe++){let ze=zt[oe];At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,oe+1,0,0,rt,mt,ze.image[It]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,oe+1,St,rt,mt,ze.image[It])}}}A(y)&&y.mipmapsAutoUpdate===!0&&v(i.TEXTURE_CUBE_MAP),yt.__version=at.version,y.onUpdate&&y.onUpdate(y)}P.__version=y.version}function Wt(P,y,Y,ht,at,yt){let ft=r.convert(Y.format,Y.colorSpace),K=r.convert(Y.type),it=S(Y.internalFormat,ft,K,Y.normalized,Y.colorSpace),vt=n.get(y),bt=n.get(Y);if(bt.__renderTarget=y,!vt.__hasExternalTextures){let B=Math.max(1,y.width>>yt),j=Math.max(1,y.height>>yt);at===i.TEXTURE_3D||at===i.TEXTURE_2D_ARRAY?e.texImage3D(at,yt,it,B,j,y.depth,0,ft,K,null):e.texImage2D(at,yt,it,B,j,0,ft,K,null)}e.bindFramebuffer(i.FRAMEBUFFER,P),ct(y)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ht,at,bt.__webglTexture,0,xt(y)):(at===i.TEXTURE_2D||at>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&at<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,ht,at,bt.__webglTexture,yt),e.bindFramebuffer(i.FRAMEBUFFER,null)}function be(P,y,Y){if(i.bindRenderbuffer(i.RENDERBUFFER,P),y.depthBuffer){let ht=y.depthTexture,at=ht&&ht.isDepthTexture?ht.type:null,yt=_(y.stencilBuffer,at),ft=y.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;ct(y)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,xt(y),yt,y.width,y.height):Y?i.renderbufferStorageMultisample(i.RENDERBUFFER,xt(y),yt,y.width,y.height):i.renderbufferStorage(i.RENDERBUFFER,yt,y.width,y.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,ft,i.RENDERBUFFER,P)}else{let ht=y.textures;for(let at=0;at<ht.length;at++){let yt=ht[at],ft=r.convert(yt.format,yt.colorSpace),K=r.convert(yt.type),it=S(yt.internalFormat,ft,K,yt.normalized,yt.colorSpace);ct(y)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,xt(y),it,y.width,y.height):Y?i.renderbufferStorageMultisample(i.RENDERBUFFER,xt(y),it,y.width,y.height):i.renderbufferStorage(i.RENDERBUFFER,it,y.width,y.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function Me(P,y,Y){let ht=y.isWebGLCubeRenderTarget===!0;if(e.bindFramebuffer(i.FRAMEBUFFER,P),!(y.depthTexture&&y.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let at=n.get(y.depthTexture);at.__renderTarget=y;let yt=ht?y.depthTexture.image[0]:y.depthTexture.image;(!at.__webglTexture||yt.width!==y.width||yt.height!==y.height)&&(yt.width=y.width,yt.height=y.height,y.depthTexture.needsUpdate=!0),ht?nt(y.depthTexture,0):q(y.depthTexture,0);let ft=at.__webglTexture,K=xt(y),it=ht?i.TEXTURE_CUBE_MAP_POSITIVE_X+Y:i.TEXTURE_2D,vt=y.depthTexture.format===$n?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(y.depthTexture.format===Xn)ct(y)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,vt,it,ft,0,K):i.framebufferTexture2D(i.FRAMEBUFFER,vt,it,ft,0);else if(y.depthTexture.format===$n)ct(y)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,vt,it,ft,0,K):i.framebufferTexture2D(i.FRAMEBUFFER,vt,it,ft,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function ge(P){let y=n.get(P),Y=P.isWebGLCubeRenderTarget===!0;if(y.__boundDepthTexture!==P.depthTexture){let ht=P.depthTexture;if(y.__depthDisposeCallback&&y.__depthDisposeCallback(),ht){let at=()=>{delete y.__boundDepthTexture,delete y.__depthDisposeCallback,ht.removeEventListener("dispose",at)};ht.addEventListener("dispose",at),y.__depthDisposeCallback=at}y.__boundDepthTexture=ht}if(P.depthTexture&&!y.__autoAllocateDepthBuffer)if(Y)for(let ht=0;ht<6;ht++)Me(y.__webglFramebuffer[ht],P,ht);else P.texture.mipmaps.length>0?Me(y.__webglFramebuffer[0],P,0):Me(y.__webglFramebuffer,P,0);else if(Y){y.__webglDepthbuffer=[];for(let ht=0;ht<6;ht++)if(e.bindFramebuffer(i.FRAMEBUFFER,y.__webglFramebuffer[ht]),y.__webglDepthbuffer[ht]===void 0)y.__webglDepthbuffer[ht]=i.createRenderbuffer(),be(y.__webglDepthbuffer[ht],P,!1);else{let at=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,yt=y.__webglDepthbuffer[ht];i.bindRenderbuffer(i.RENDERBUFFER,yt),i.framebufferRenderbuffer(i.FRAMEBUFFER,at,i.RENDERBUFFER,yt)}}else if(P.texture.mipmaps.length>0?e.bindFramebuffer(i.FRAMEBUFFER,y.__webglFramebuffer[0]):e.bindFramebuffer(i.FRAMEBUFFER,y.__webglFramebuffer),y.__webglDepthbuffer===void 0)y.__webglDepthbuffer=i.createRenderbuffer(),be(y.__webglDepthbuffer,P,!1);else{let at=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,yt=y.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,yt),i.framebufferRenderbuffer(i.FRAMEBUFFER,at,i.RENDERBUFFER,yt)}e.bindFramebuffer(i.FRAMEBUFFER,null)}function Te(P,y,Y){let ht=n.get(P);y!==void 0&&Wt(ht.__webglFramebuffer,P,P.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),Y!==void 0&&ge(P)}function Yt(P){let y=P.texture,Y=n.get(P),ht=n.get(y);P.addEventListener("dispose",R),H(P);let at=P.textures,yt=P.isWebGLCubeRenderTarget===!0,ft=at.length>1;if(ft||(ht.__webglTexture===void 0&&(ht.__webglTexture=i.createTexture()),ht.__version=y.version,a.memory.textures++),yt){Y.__webglFramebuffer=[];for(let K=0;K<6;K++)if(y.mipmaps.length>0){Y.__webglFramebuffer[K]=[];for(let it=0;it<y.mipmaps.length;it++)Y.__webglFramebuffer[K][it]=i.createFramebuffer()}else Y.__webglFramebuffer[K]=i.createFramebuffer()}else{if(y.mipmaps.length>0){Y.__webglFramebuffer=[];for(let K=0;K<y.mipmaps.length;K++)Y.__webglFramebuffer[K]=i.createFramebuffer()}else Y.__webglFramebuffer=i.createFramebuffer();if(ft)for(let K=0,it=at.length;K<it;K++){let vt=n.get(at[K]);vt.__webglTexture===void 0&&(vt.__webglTexture=i.createTexture(),a.memory.textures++)}if(P.samples>0&&ct(P)===!1){Y.__webglMultisampledFramebuffer=i.createFramebuffer(),Y.__webglColorRenderbuffer=[],e.bindFramebuffer(i.FRAMEBUFFER,Y.__webglMultisampledFramebuffer);for(let K=0;K<at.length;K++){let it=at[K];Y.__webglColorRenderbuffer[K]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,Y.__webglColorRenderbuffer[K]);let vt=r.convert(it.format,it.colorSpace),bt=r.convert(it.type),B=S(it.internalFormat,vt,bt,it.normalized,it.colorSpace,P.isXRRenderTarget===!0),j=xt(P);i.renderbufferStorageMultisample(i.RENDERBUFFER,j,B,P.width,P.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+K,i.RENDERBUFFER,Y.__webglColorRenderbuffer[K])}i.bindRenderbuffer(i.RENDERBUFFER,null),P.depthBuffer&&(Y.__webglDepthRenderbuffer=i.createRenderbuffer(),be(Y.__webglDepthRenderbuffer,P,!0)),e.bindFramebuffer(i.FRAMEBUFFER,null)}}if(yt){e.bindTexture(i.TEXTURE_CUBE_MAP,ht.__webglTexture),Mt(i.TEXTURE_CUBE_MAP,y);for(let K=0;K<6;K++)if(y.mipmaps.length>0)for(let it=0;it<y.mipmaps.length;it++)Wt(Y.__webglFramebuffer[K][it],P,y,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+K,it);else Wt(Y.__webglFramebuffer[K],P,y,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+K,0);A(y)?v(i.TEXTURE_CUBE_MAP):y.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,y.mipmaps.length-1),e.unbindTexture()}else if(ft){for(let K=0,it=at.length;K<it;K++){let vt=at[K],bt=n.get(vt),B=i.TEXTURE_2D;(P.isWebGL3DRenderTarget||P.isWebGLArrayRenderTarget)&&(B=P.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),e.bindTexture(B,bt.__webglTexture),Mt(B,vt),Wt(Y.__webglFramebuffer,P,vt,i.COLOR_ATTACHMENT0+K,B,0),A(vt)&&v(B)}e.unbindTexture()}else{let K=i.TEXTURE_2D;if((P.isWebGL3DRenderTarget||P.isWebGLArrayRenderTarget)&&(K=P.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),e.bindTexture(K,ht.__webglTexture),Mt(K,y),y.mipmaps.length>0)for(let it=0;it<y.mipmaps.length;it++)Wt(Y.__webglFramebuffer[it],P,y,i.COLOR_ATTACHMENT0,K,it);else Wt(Y.__webglFramebuffer,P,y,i.COLOR_ATTACHMENT0,K,0);A(y)?v(K):y.mipmaps.length>0&&i.texParameteri(K,i.TEXTURE_MAX_LEVEL,y.mipmaps.length-1),e.unbindTexture()}P.depthBuffer&&ge(P)}function L(P){let y=P.textures;for(let Y=0,ht=y.length;Y<ht;Y++){let at=y[Y];if(A(at)&&at.mipmapsAutoUpdate===!0){let yt=I(P),ft=n.get(at).__webglTexture;e.bindTexture(yt,ft),v(yt),e.unbindTexture()}}}let Tt=[];function Dt(P){if(P.samples>0){if(ct(P)===!1){let y=P.textures,Y=P.width,ht=P.height,at=i.COLOR_BUFFER_BIT,yt=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,ft=n.get(P),K=y.length>1;if(K)for(let vt=0;vt<y.length;vt++)e.bindFramebuffer(i.FRAMEBUFFER,ft.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+vt,i.RENDERBUFFER,null),e.bindFramebuffer(i.FRAMEBUFFER,ft.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+vt,i.TEXTURE_2D,null,0);e.bindFramebuffer(i.READ_FRAMEBUFFER,ft.__webglMultisampledFramebuffer),P.texture.mipmaps.length>0?e.bindFramebuffer(i.DRAW_FRAMEBUFFER,ft.__webglFramebuffer[0]):e.bindFramebuffer(i.DRAW_FRAMEBUFFER,ft.__webglFramebuffer);for(let vt=0;vt<y.length;vt++){if(P.resolveDepthBuffer&&(P.depthBuffer&&(at|=i.DEPTH_BUFFER_BIT),P.stencilBuffer&&P.resolveStencilBuffer&&(at|=i.STENCIL_BUFFER_BIT)),K){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,ft.__webglColorRenderbuffer[vt]);let bt=n.get(y[vt]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,bt,0)}i.blitFramebuffer(0,0,Y,ht,0,0,Y,ht,at,i.NEAREST),c===!0&&(Tt.length=0,Tt.push(i.COLOR_ATTACHMENT0+vt),P.depthBuffer&&P.storeMultisampledDepthBuffer===!1&&Tt.push(yt),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,Tt))}if(e.bindFramebuffer(i.READ_FRAMEBUFFER,null),e.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),K)for(let vt=0;vt<y.length;vt++){e.bindFramebuffer(i.FRAMEBUFFER,ft.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+vt,i.RENDERBUFFER,ft.__webglColorRenderbuffer[vt]);let bt=n.get(y[vt]).__webglTexture;e.bindFramebuffer(i.FRAMEBUFFER,ft.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+vt,i.TEXTURE_2D,bt,0)}e.bindFramebuffer(i.DRAW_FRAMEBUFFER,ft.__webglMultisampledFramebuffer)}else if(P.depthBuffer&&P.storeMultisampledDepthBuffer===!1&&c){let y=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[y])}}}function xt(P){return Math.min(s.maxSamples,P.samples)}function ct(P){let y=n.get(P);return P.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&y.__useRenderToTexture!==!1}function ue(P){let y=a.render.frame;h.get(P)!==y&&(h.set(P,y),P.update())}function Bt(P,y){let Y=P.colorSpace,ht=P.format,at=P.type;return P.isCompressedTexture===!0||P.isVideoTexture===!0||Y!==Fn&&Y!==hi&&(xe.getTransfer(Y)===we?(ht!==Gn||at!==un)&&Qt("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):Jt("WebGLTextures: Unsupported texture color space:",Y)),y}function Zt(P){return typeof HTMLImageElement<"u"&&P instanceof HTMLImageElement?(l.width=P.naturalWidth||P.width,l.height=P.naturalHeight||P.height):typeof VideoFrame<"u"&&P instanceof VideoFrame?(l.width=P.displayWidth,l.height=P.displayHeight):(l.width=P.width,l.height=P.height),l}this.allocateTextureUnit=Q,this.resetTextureUnits=z,this.getTextureUnits=X,this.setTextureUnits=V,this.setTexture2D=q,this.setTexture2DArray=et,this.setTexture3D=st,this.setTextureCube=nt,this.rebindTextures=Te,this.setupRenderTarget=Yt,this.updateRenderTargetMipmap=L,this.updateMultisampleRenderTarget=Dt,this.setupDepthRenderbuffer=ge,this.setupFrameBufferTexture=Wt,this.useMultisampledRTT=ct,this.dispose=C}function Q0(i,t){function e(n,s=hi){let r,a=xe.getTransfer(s);if(n===un)return i.UNSIGNED_BYTE;if(n===Ua)return i.UNSIGNED_SHORT_4_4_4_4;if(n===Fa)return i.UNSIGNED_SHORT_5_5_5_1;if(n===Ic)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===Pc)return i.UNSIGNED_INT_10F_11F_11F_REV;if(n===Cc)return i.BYTE;if(n===Rc)return i.SHORT;if(n===ys)return i.UNSIGNED_SHORT;if(n===Na)return i.INT;if(n===Bn)return i.UNSIGNED_INT;if(n===An)return i.FLOAT;if(n===zn)return i.HALF_FLOAT;if(n===Lc)return i.ALPHA;if(n===Dc)return i.RGB;if(n===Gn)return i.RGBA;if(n===Xn)return i.DEPTH_COMPONENT;if(n===$n)return i.DEPTH_STENCIL;if(n===Nc)return i.RED;if(n===Oa)return i.RED_INTEGER;if(n===Ei)return i.RG;if(n===Ba)return i.RG_INTEGER;if(n===za)return i.RGBA_INTEGER;if(n===sr||n===rr||n===ar||n===or)if(a===we)if(r=t.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===sr)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===rr)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===ar)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===or)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=t.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===sr)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===rr)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===ar)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===or)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===Ga||n===ka||n===Va||n===Ha)if(r=t.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===Ga)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===ka)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===Va)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===Ha)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===Wa||n===qa||n===Xa||n===Ya||n===Za||n===cr||n===Ja)if(r=t.get("WEBGL_compressed_texture_etc"),r!==null){if(n===Wa||n===qa)return a===we?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===Xa)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===Ya)return r.COMPRESSED_R11_EAC;if(n===Za)return r.COMPRESSED_SIGNED_R11_EAC;if(n===cr)return r.COMPRESSED_RG11_EAC;if(n===Ja)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===$a||n===Ka||n===Qa||n===ja||n===to||n===eo||n===no||n===io||n===so||n===ro||n===ao||n===oo||n===co||n===lo)if(r=t.get("WEBGL_compressed_texture_astc"),r!==null){if(n===$a)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===Ka)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===Qa)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===ja)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===to)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===eo)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===no)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===io)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===so)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===ro)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===ao)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===oo)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===co)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===lo)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===ho||n===uo||n===fo)if(r=t.get("EXT_texture_compression_bptc"),r!==null){if(n===ho)return a===we?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===uo)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===fo)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===po||n===mo||n===lr||n===go)if(r=t.get("EXT_texture_compression_rgtc"),r!==null){if(n===po)return r.COMPRESSED_RED_RGTC1_EXT;if(n===mo)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===lr)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===go)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===Hi?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:e}}var j0=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,tg=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,tl=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(t,e){if(this.texture===null){let n=new Zs(t.texture);(t.depthNear!==e.depthNear||t.depthFar!==e.depthFar)&&(this.depthNear=t.depthNear,this.depthFar=t.depthFar),this.texture=n}}getMesh(t){if(this.texture!==null&&this.mesh===null){let e=t.cameras[0].viewport,n=new Zn({vertexShader:j0,fragmentShader:tg,uniforms:{depthColor:{value:this.texture},depthWidth:{value:e.z},depthHeight:{value:e.w}}});this.mesh=new jt(new Js(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},el=class extends Yn{constructor(t,e){super();let n=this,s=null,r=1,a=null,o="local-floor",c=1,l=null,h=null,p=null,u=null,m=null,g=null,x=typeof XRWebGLBinding<"u",d=new tl,f={},M=e.getContextAttributes(),A=null,v=null,I=[],S=[],_=new he,E=null,H=null,O=new sn;O.viewport=new Re;let U=new sn;U.viewport=new Re;let R=[O,U],T=new La,w=null,C=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(k){let q=I[k];return q===void 0&&(q=new ps,I[k]=q),q.getTargetRaySpace()},this.getControllerGrip=function(k){let q=I[k];return q===void 0&&(q=new ps,I[k]=q),q.getGripSpace()},this.getHand=function(k){let q=I[k];return q===void 0&&(q=new ps,I[k]=q),q.getHandSpace()};function D(k){let q=S.indexOf(k.inputSource);if(q===-1)return;let et=I[q];et!==void 0&&(et.update(k.inputSource,k.frame,l||a),et.dispatchEvent({type:k.type,data:k.inputSource}))}function F(){s.removeEventListener("select",D),s.removeEventListener("selectstart",D),s.removeEventListener("selectend",D),s.removeEventListener("squeeze",D),s.removeEventListener("squeezestart",D),s.removeEventListener("squeezeend",D),s.removeEventListener("end",F),s.removeEventListener("inputsourceschange",G);for(let k=0;k<I.length;k++){let q=S[k];q!==null&&(S[k]=null,I[k].disconnect(q))}w=null,C=null,d.reset();for(let k in f)delete f[k];if(t.setRenderTarget(A),m=null,u=null,p=null,s=null,v=null,Q.stop(),n.isPresenting=!1,t.setPixelRatio(E),t.setSize(_.width,_.height,!1),H!==null){let k=H.camera;k.fov=H.fov,k.zoom=H.zoom,k.updateProjectionMatrix(),H=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(k){r=k,n.isPresenting===!0&&Qt("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(k){o=k,n.isPresenting===!0&&Qt("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return l||a},this.setReferenceSpace=function(k){l=k},this.getBaseLayer=function(){return u!==null?u:m},this.getBinding=function(){return p===null&&x&&(p=new XRWebGLBinding(s,e)),p},this.getFrame=function(){return g},this.getSession=function(){return s},this.setSession=async function(k){if(s=k,s!==null){if(A=t.getRenderTarget(),s.addEventListener("select",D),s.addEventListener("selectstart",D),s.addEventListener("selectend",D),s.addEventListener("squeeze",D),s.addEventListener("squeezestart",D),s.addEventListener("squeezeend",D),s.addEventListener("end",F),s.addEventListener("inputsourceschange",G),M.xrCompatible!==!0&&await e.makeXRCompatible(),E=t.getPixelRatio(),t.getSize(_),x&&"createProjectionLayer"in XRWebGLBinding.prototype){let et=null,st=null,nt=null;M.depth&&(nt=M.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,et=M.stencil?$n:Xn,st=M.stencil?Hi:Bn);let ut={colorFormat:e.RGBA8,depthFormat:nt,scaleFactor:r};p=this.getBinding(),u=p.createProjectionLayer(ut),s.updateRenderState({layers:[u]}),t.setPixelRatio(1),t.setSize(u.textureWidth,u.textureHeight,!1),v=new gn(u.textureWidth,u.textureHeight,{format:Gn,type:un,depthTexture:new ai(u.textureWidth,u.textureHeight,st,void 0,void 0,void 0,void 0,void 0,void 0,et),stencilBuffer:M.stencil,colorSpace:t.outputColorSpace,samples:M.antialias?4:0,resolveDepthBuffer:u.ignoreDepthValues===!1,resolveStencilBuffer:u.ignoreDepthValues===!1,storeMultisampledDepthBuffer:u.ignoreDepthValues===!1,storeMultisampledStencilBuffer:u.ignoreDepthValues===!1})}else{let et={antialias:M.antialias,alpha:!0,depth:M.depth,stencil:M.stencil,framebufferScaleFactor:r};m=new XRWebGLLayer(s,e,et),s.updateRenderState({baseLayer:m}),t.setPixelRatio(1),t.setSize(m.framebufferWidth,m.framebufferHeight,!1),v=new gn(m.framebufferWidth,m.framebufferHeight,{format:Gn,type:un,colorSpace:t.outputColorSpace,stencilBuffer:M.stencil,resolveDepthBuffer:m.ignoreDepthValues===!1,resolveStencilBuffer:m.ignoreDepthValues===!1,storeMultisampledDepthBuffer:m.ignoreDepthValues===!1,storeMultisampledStencilBuffer:m.ignoreDepthValues===!1})}v.isXRRenderTarget=!0,this.setFoveation(c),l=null,a=await s.requestReferenceSpace(o),Q.setContext(s),Q.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode},this.getDepthTexture=function(){return d.getDepthTexture()};function G(k){for(let q=0;q<k.removed.length;q++){let et=k.removed[q],st=S.indexOf(et);st>=0&&(S[st]=null,I[st].disconnect(et))}for(let q=0;q<k.added.length;q++){let et=k.added[q],st=S.indexOf(et);if(st===-1){for(let ut=0;ut<I.length;ut++)if(ut>=S.length){S.push(et),st=ut;break}else if(S[ut]===null){S[ut]=et,st=ut;break}if(st===-1)break}let nt=I[st];nt&&nt.connect(et)}}function N(k,q){q===null?k.matrixWorld.copy(k.matrix):k.matrixWorld.multiplyMatrices(q.matrixWorld,k.matrix),k.matrixWorldInverse.copy(k.matrixWorld).invert()}this.updateCamera=function(k){if(s===null)return;let q=k.near,et=k.far;d.texture!==null&&(d.depthNear>0&&(q=d.depthNear),d.depthFar>0&&(et=d.depthFar)),T.near=U.near=O.near=q,T.far=U.far=O.far=et,(w!==T.near||C!==T.far)&&(s.updateRenderState({depthNear:T.near,depthFar:T.far}),w=T.near,C=T.far),T.layers.mask=k.layers.mask|6,O.layers.mask=T.layers.mask&-5,U.layers.mask=T.layers.mask&-3;let st=k.parent,nt=T.cameras;N(T,st);for(let ut=0;ut<nt.length;ut++)N(nt[ut],st);T.projectionMatrix.copy(O.projectionMatrix),T.projectionMatrixInverse.copy(O.projectionMatrixInverse),H===null&&k.isPerspectiveCamera&&(H={camera:k,fov:k.fov,zoom:k.zoom}),z(k,T,st)};function z(k,q,et){et===null?k.matrix.copy(q.matrixWorld):(k.matrix.copy(et.matrixWorld),k.matrix.invert(),k.matrix.multiply(q.matrixWorld)),k.matrix.decompose(k.position,k.quaternion,k.scale),k.updateMatrixWorld(!0),k.projectionMatrix.copy(q.projectionMatrix),k.projectionMatrixInverse.copy(q.projectionMatrixInverse),k.isPerspectiveCamera&&(k.fov=ua*2*Math.atan(1/k.projectionMatrix.elements[5]),k.zoom=1)}this.getCamera=function(){return T},this.getFoveation=function(){if(!(u===null&&m===null))return c},this.setFoveation=function(k){c=k,u!==null&&(u.fixedFoveation=k),m!==null&&m.fixedFoveation!==void 0&&(m.fixedFoveation=k)},this.hasDepthSensing=function(){return d.texture!==null},this.getDepthSensingMesh=function(){return d.getMesh(T)},this.getCameraTexture=function(k){return f[k]};let X=null;function V(k,q){if(h=q.getViewerPose(l||a),g=q,h!==null){let et=h.views;m!==null&&(t.setRenderTargetFramebuffer(v,m.framebuffer),t.setRenderTarget(v));let st=!1;et.length!==T.cameras.length&&(T.cameras.length=0,st=!0);for(let ot=0;ot<et.length;ot++){let Mt=et[ot],Rt=null;if(m!==null)Rt=m.getViewport(Mt);else{let wt=p.getViewSubImage(u,Mt);Rt=wt.viewport,ot===0&&(t.setRenderTargetTextures(v,wt.colorTexture,wt.depthStencilTexture),t.setRenderTarget(v))}let pt=R[ot];pt===void 0&&(pt=new sn,pt.layers.enable(ot),pt.viewport=new Re,R[ot]=pt),pt.matrix.fromArray(Mt.transform.matrix),pt.matrix.decompose(pt.position,pt.quaternion,pt.scale),pt.projectionMatrix.fromArray(Mt.projectionMatrix),pt.projectionMatrixInverse.copy(pt.projectionMatrix).invert(),pt.viewport.set(Rt.x,Rt.y,Rt.width,Rt.height),ot===0&&(T.matrix.copy(pt.matrix),T.matrix.decompose(T.position,T.quaternion,T.scale)),st===!0&&T.cameras.push(pt)}let nt=s.enabledFeatures;if(nt&&nt.includes("depth-sensing")&&s.depthUsage=="gpu-optimized"&&x){p=n.getBinding();let ot=p.getDepthInformation(et[0]);ot&&ot.isValid&&ot.texture&&d.init(ot,s.renderState)}if(nt&&nt.includes("camera-access")&&x){t.state.unbindTexture(),p=n.getBinding();for(let ot=0;ot<et.length;ot++){let Mt=et[ot].camera;if(Mt){let Rt=f[Mt];Rt||(Rt=new Zs,f[Mt]=Rt);let pt=p.getCameraImage(Mt);Rt.sourceTexture=pt}}}}for(let et=0;et<I.length;et++){let st=S[et],nt=I[et];st!==null&&nt!==void 0&&nt.update(st,q,l||a)}X&&X(k,q),q.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:q}),g=null}let Q=new nu;Q.setAnimationLoop(V),this.setAnimationLoop=function(k){X=k},this.dispose=function(){}}},eg=new Ce,fu=new te;fu.set(-1,0,0,0,1,0,0,0,1);function ng(i,t){function e(d,f){d.matrixAutoUpdate===!0&&d.updateMatrix(),f.value.copy(d.matrix)}function n(d,f){f.color.getRGB(d.fogColor.value,kc(i)),f.isFog?(d.fogNear.value=f.near,d.fogFar.value=f.far):f.isFogExp2&&(d.fogDensity.value=f.density)}function s(d,f,M,A,v){f.isNodeMaterial?f.uniformsNeedUpdate=!1:f.isMeshBasicMaterial?r(d,f):f.isMeshLambertMaterial?(r(d,f),f.envMap&&(d.envMapIntensity.value=f.envMapIntensity)):f.isMeshToonMaterial?(r(d,f),p(d,f)):f.isMeshPhongMaterial?(r(d,f),h(d,f),f.envMap&&(d.envMapIntensity.value=f.envMapIntensity)):f.isMeshStandardMaterial?(r(d,f),u(d,f),f.isMeshPhysicalMaterial&&m(d,f,v)):f.isMeshMatcapMaterial?(r(d,f),g(d,f)):f.isMeshDepthMaterial?r(d,f):f.isMeshDistanceMaterial?(r(d,f),x(d,f)):f.isMeshNormalMaterial?r(d,f):f.isLineBasicMaterial?(a(d,f),f.isLineDashedMaterial&&o(d,f)):f.isPointsMaterial?c(d,f,M,A):f.isSpriteMaterial?l(d,f):f.isShadowMaterial?(d.color.value.copy(f.color),d.opacity.value=f.opacity):f.isShaderMaterial&&(f.uniformsNeedUpdate=!1)}function r(d,f){d.opacity.value=f.opacity,f.color&&d.diffuse.value.copy(f.color),f.emissive&&d.emissive.value.copy(f.emissive).multiplyScalar(f.emissiveIntensity),f.map&&(d.map.value=f.map,e(f.map,d.mapTransform)),f.alphaMap&&(d.alphaMap.value=f.alphaMap,e(f.alphaMap,d.alphaMapTransform)),f.bumpMap&&(d.bumpMap.value=f.bumpMap,e(f.bumpMap,d.bumpMapTransform),d.bumpScale.value=f.bumpScale,f.side===Je&&(d.bumpScale.value*=-1)),f.normalMap&&(d.normalMap.value=f.normalMap,e(f.normalMap,d.normalMapTransform),d.normalScale.value.copy(f.normalScale),f.side===Je&&d.normalScale.value.negate()),f.displacementMap&&(d.displacementMap.value=f.displacementMap,e(f.displacementMap,d.displacementMapTransform),d.displacementScale.value=f.displacementScale,d.displacementBias.value=f.displacementBias),f.emissiveMap&&(d.emissiveMap.value=f.emissiveMap,e(f.emissiveMap,d.emissiveMapTransform)),f.specularMap&&(d.specularMap.value=f.specularMap,e(f.specularMap,d.specularMapTransform)),f.alphaTest>0&&(d.alphaTest.value=f.alphaTest);let M=t.get(f),A=M.envMap,v=M.envMapRotation;A&&(d.envMap.value=A,d.envMapRotation.value.setFromMatrix4(eg.makeRotationFromEuler(v)).transpose(),A.isCubeTexture&&A.isRenderTargetTexture===!1&&d.envMapRotation.value.premultiply(fu),d.reflectivity.value=f.reflectivity,d.ior.value=f.ior,d.refractionRatio.value=f.refractionRatio),f.lightMap&&(d.lightMap.value=f.lightMap,d.lightMapIntensity.value=f.lightMapIntensity,e(f.lightMap,d.lightMapTransform)),f.aoMap&&(d.aoMap.value=f.aoMap,d.aoMapIntensity.value=f.aoMapIntensity,e(f.aoMap,d.aoMapTransform))}function a(d,f){d.diffuse.value.copy(f.color),d.opacity.value=f.opacity,f.map&&(d.map.value=f.map,e(f.map,d.mapTransform))}function o(d,f){d.dashSize.value=f.dashSize,d.totalSize.value=f.dashSize+f.gapSize,d.scale.value=f.scale}function c(d,f,M,A){d.diffuse.value.copy(f.color),d.opacity.value=f.opacity,d.size.value=f.size*M,d.scale.value=A*.5,f.map&&(d.map.value=f.map,e(f.map,d.uvTransform)),f.alphaMap&&(d.alphaMap.value=f.alphaMap,e(f.alphaMap,d.alphaMapTransform)),f.alphaTest>0&&(d.alphaTest.value=f.alphaTest)}function l(d,f){d.diffuse.value.copy(f.color),d.opacity.value=f.opacity,d.rotation.value=f.rotation,f.map&&(d.map.value=f.map,e(f.map,d.mapTransform)),f.alphaMap&&(d.alphaMap.value=f.alphaMap,e(f.alphaMap,d.alphaMapTransform)),f.alphaTest>0&&(d.alphaTest.value=f.alphaTest)}function h(d,f){d.specular.value.copy(f.specular),d.shininess.value=Math.max(f.shininess,1e-4)}function p(d,f){f.gradientMap&&(d.gradientMap.value=f.gradientMap)}function u(d,f){d.metalness.value=f.metalness,f.metalnessMap&&(d.metalnessMap.value=f.metalnessMap,e(f.metalnessMap,d.metalnessMapTransform)),d.roughness.value=f.roughness,f.roughnessMap&&(d.roughnessMap.value=f.roughnessMap,e(f.roughnessMap,d.roughnessMapTransform)),f.envMap&&(d.envMapIntensity.value=f.envMapIntensity)}function m(d,f,M){d.ior.value=f.ior,f.diffuseRoughness>0&&(d.diffuseRoughness.value=f.diffuseRoughness,f.diffuseRoughnessMap&&(d.diffuseRoughnessMap.value=f.diffuseRoughnessMap,e(f.diffuseRoughnessMap,d.diffuseRoughnessMapTransform))),f.sheen>0&&(d.sheenColor.value.copy(f.sheenColor).multiplyScalar(f.sheen),d.sheenRoughness.value=f.sheenRoughness,f.sheenColorMap&&(d.sheenColorMap.value=f.sheenColorMap,e(f.sheenColorMap,d.sheenColorMapTransform)),f.sheenRoughnessMap&&(d.sheenRoughnessMap.value=f.sheenRoughnessMap,e(f.sheenRoughnessMap,d.sheenRoughnessMapTransform))),f.clearcoat>0&&(d.clearcoat.value=f.clearcoat,d.clearcoatRoughness.value=f.clearcoatRoughness,f.clearcoatMap&&(d.clearcoatMap.value=f.clearcoatMap,e(f.clearcoatMap,d.clearcoatMapTransform)),f.clearcoatRoughnessMap&&(d.clearcoatRoughnessMap.value=f.clearcoatRoughnessMap,e(f.clearcoatRoughnessMap,d.clearcoatRoughnessMapTransform)),f.clearcoatNormalMap&&(d.clearcoatNormalMap.value=f.clearcoatNormalMap,e(f.clearcoatNormalMap,d.clearcoatNormalMapTransform),d.clearcoatNormalScale.value.copy(f.clearcoatNormalScale),f.side===Je&&d.clearcoatNormalScale.value.negate())),f.dispersion>0&&(d.dispersion.value=f.dispersion),f.retroreflectivity>0&&(d.retroreflectivity.value=f.retroreflectivity),f.iridescence>0&&(d.iridescence.value=f.iridescence,d.iridescenceIOR.value=f.iridescenceIOR,d.iridescenceThicknessMinimum.value=f.iridescenceThicknessMinimum,d.iridescenceThicknessMaximum.value=f.iridescenceThicknessMaximum,f.iridescenceMap&&(d.iridescenceMap.value=f.iridescenceMap,e(f.iridescenceMap,d.iridescenceMapTransform)),f.iridescenceThicknessMap&&(d.iridescenceThicknessMap.value=f.iridescenceThicknessMap,e(f.iridescenceThicknessMap,d.iridescenceThicknessMapTransform))),f.transmission>0&&(d.transmission.value=f.transmission,d.transmissionSamplerMap.value=M.texture,d.transmissionSamplerSize.value.set(M.width,M.height),f.transmissionMap&&(d.transmissionMap.value=f.transmissionMap,e(f.transmissionMap,d.transmissionMapTransform)),d.thickness.value=f.thickness,f.thicknessMap&&(d.thicknessMap.value=f.thicknessMap,e(f.thicknessMap,d.thicknessMapTransform)),d.attenuationDistance.value=f.attenuationDistance,d.attenuationColor.value.copy(f.attenuationColor)),f.anisotropy>0&&(d.anisotropyVector.value.set(f.anisotropy*Math.cos(f.anisotropyRotation),f.anisotropy*Math.sin(f.anisotropyRotation)),f.anisotropyMap&&(d.anisotropyMap.value=f.anisotropyMap,e(f.anisotropyMap,d.anisotropyMapTransform))),d.specularIntensity.value=f.specularIntensity,d.specularColor.value.copy(f.specularColor),f.specularColorMap&&(d.specularColorMap.value=f.specularColorMap,e(f.specularColorMap,d.specularColorMapTransform)),f.specularIntensityMap&&(d.specularIntensityMap.value=f.specularIntensityMap,e(f.specularIntensityMap,d.specularIntensityMapTransform))}function g(d,f){f.matcap&&(d.matcap.value=f.matcap)}function x(d,f){let M=t.get(f).light;d.referencePosition.value.setFromMatrixPosition(M.matrixWorld),d.nearDistance.value=M.shadow.camera.near,d.farDistance.value=M.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function ig(i,t,e,n){let s={},r={};function a(M,A){let v=A.program;n.uniformBlockBinding(M,v,s[M.id])}function o(M,A){let v=s[M.id];v===void 0&&(g(M),v=c(M),s[M.id]=v,M.addEventListener("dispose",d));let I=A.program;n.updateUBOMapping(M,I);let S=t.render.frame;r[M.id]!==S&&(l(M),r[M.id]=S)}function c(M){let A=i.createBuffer(),v=M.__size,I=M.usage;return i.bindBuffer(i.UNIFORM_BUFFER,A),i.bufferData(i.UNIFORM_BUFFER,v,I),i.bindBuffer(i.UNIFORM_BUFFER,null),A}function l(M){let A=s[M.id],v=M.uniforms,I=M.__cache;i.bindBuffer(i.UNIFORM_BUFFER,A);for(let S=0,_=v.length;S<_;S++){let E=v[S];if(Array.isArray(E))for(let H=0,O=E.length;H<O;H++)h(E[H],S,H,I);else h(E,S,0,I)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function h(M,A,v,I){if(u(M,A,v,I)===!0){let S=M.__offset,_=M.value;if(Array.isArray(_)){let E=0;for(let H=0;H<_.length;H++){let O=_[H],U=x(O,!0);p(O,M.__data,E),E+=U.storage/Float32Array.BYTES_PER_ELEMENT}}else p(_,M.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,S,M.__data)}}function p(M,A,v){typeof M=="number"||typeof M=="boolean"?A[v]=M:M.isMatrix3?(A[v]=M.elements[0],A[v+1]=M.elements[1],A[v+2]=M.elements[2],A[v+3]=0,A[v+4]=M.elements[3],A[v+5]=M.elements[4],A[v+6]=M.elements[5],A[v+7]=0,A[v+8]=M.elements[6],A[v+9]=M.elements[7],A[v+10]=M.elements[8],A[v+11]=0):ArrayBuffer.isView(M)?A.set(M.subarray(0,A.length-v),v):M.toArray(A,v)}function u(M,A,v,I){let S=M.value,_=A+"_"+v;if(Array.isArray(S)){I[_]===void 0&&(I[_]=[]);let E=I[_],H=!1;for(let O=0;O<S.length;O++)m(S[O],E,O)===!0&&(H=!0);return H}return m(S,I,_)}function m(M,A,v){if(A[v]===void 0)return typeof M=="number"||typeof M=="boolean"?A[v]=M:ArrayBuffer.isView(M)?A[v]=M.slice():A[v]=M.clone(),!0;{let I=A[v];if(typeof M=="number"||typeof M=="boolean"){if(I!==M)return A[v]=M,!0}else{if(ArrayBuffer.isView(M))return!0;if(I.equals(M)===!1)return I.copy(M),!0}}return!1}function g(M){let A=M.uniforms,v=0,I=16;for(let _=0,E=A.length;_<E;_++){let H=Array.isArray(A[_])?A[_]:[A[_]];for(let O=0,U=H.length;O<U;O++){let R=H[O],T=Array.isArray(R.value)?R.value:[R.value],w=Array.isArray(A[_])||Array.isArray(R.value),C=v;for(let F=0,G=T.length;F<G;F++){let N=T[F],z=x(N,w),X=v%I,V=X%z.boundary,Q=X+V;v+=V,Q!==0&&I-Q<z.storage&&(v+=I-Q),F===0&&(C=v),v+=z.storage}let D=R.type==="int"?Int32Array:R.type==="uint"?Uint32Array:Float32Array;R.__data=new D((v-C)/Float32Array.BYTES_PER_ELEMENT),R.__offset=C}}let S=v%I;return S>0&&(v+=I-S),M.__size=v,M.__cache={},this}function x(M,A){let v={boundary:0,storage:0};return typeof M=="number"||typeof M=="boolean"?(v.boundary=4,v.storage=4):M.isVector2?(v.boundary=8,v.storage=8):M.isVector3||M.isColor?(v.boundary=16,v.storage=12):M.isVector4?(v.boundary=16,v.storage=16):M.isMatrix3?(v.boundary=16,v.storage=48):M.isMatrix4?(v.boundary=16,v.storage=64):M.isTexture?Qt("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(M)?(v.boundary=16,v.storage=M.byteLength):Qt("WebGLRenderer: Unsupported uniform value type.",M),A===!0&&(v.boundary=16,v.storage=Math.ceil(v.storage/16)*16),v}function d(M){let A=M.target;A.removeEventListener("dispose",d),i.deleteBuffer(s[A.id]),delete s[A.id],delete r[A.id]}function f(){for(let M in s)i.deleteBuffer(s[M]);s={},r={}}return{bind:a,update:o,dispose:f}}var sg=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),Kn=null;function rg(){return Kn===null&&(Kn=new yi(sg,16,16,Ei,zn),Kn.name="DFG_LUT",Kn.minFilter=Ve,Kn.magFilter=Ve,Kn.wrapS=bn,Kn.wrapT=bn,Kn.generateMipmaps=!1,Kn.needsUpdate=!0),Kn}var To=class{constructor(t={}){let{canvas:e=Eh(),context:n=null,depth:s=!0,stencil:r=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:l=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:p=!1,reversedDepthBuffer:u=!1,outputBufferType:m=un}=t;this.isWebGLRenderer=!0;let g;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");g=n.getContextAttributes().alpha}else g=a;let x=m,d=new Set([za,Ba,Oa]),f=new Set([un,Bn,ys,Hi,Ua,Fa]),M=new Uint32Array(4),A=new Int32Array(4),v={textures:[],min:[],max:[],resolution:[],intensity:[]},I=null,S=null,_=[],E=[],H=null;this.domElement=e,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Jn,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let O=this,U=!1,R=null,T=null,w=null,C=null;this._outputColorSpace=mn;let D=0,F=0,G=null,N=-1,z=null,X=new Re,V=new Re,Q=null,k=new ne(0),q=0,et=e.width,st=e.height,nt=1,ut=null,_t=null,ot=new Re(0,0,et,st),Mt=new Re(0,0,et,st),Rt=!1,pt=new bi,wt=new ga,Ot=!1,se=!1,Wt=new Ce,be=new J,Me=new Re,ge={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},Te=!1;function Yt(){return G===null?nt:1}let L=n;function Tt(b,W){return e.getContext(b,W)}let Dt,xt,ct,ue,Bt,Zt,P,y,Y,ht,at,yt,ft,K,it,vt,bt,B,j,rt,mt,St,At;try{let b={alpha:!0,depth:s,stencil:r,antialias:o,premultipliedAlpha:c,preserveDrawingBuffer:l,powerPreference:h,failIfMajorPerformanceCaveat:p};if("setAttribute"in e&&e.setAttribute("data-engine",`three.js r${"188"}`),e.addEventListener("webglcontextlost",$t,!1),e.addEventListener("webglcontextrestored",zt,!1),e.addEventListener("webglcontextcreationerror",It,!1),L===null){let W="webgl2";if(L=Tt(W,b),L===null)throw Tt(W)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}qt()}catch(b){throw e.removeEventListener("webglcontextlost",$t,!1),e.removeEventListener("webglcontextrestored",zt,!1),e.removeEventListener("webglcontextcreationerror",It,!1),Jt("WebGLRenderer: "+b.message),b}function qt(){Dt=new gm(L),Dt.init(),mt=new Q0(L,Dt),xt=new rm(L,Dt,t,mt),ct=new $0(L,Dt),xt.reversedDepthBuffer&&u&&ct.buffers.depth.setReversed(!0),T=L.createFramebuffer(),w=L.createFramebuffer(),C=L.createFramebuffer(),ue=new vm(L),Bt=new F0,Zt=new K0(L,Dt,ct,Bt,xt,mt,ue),P=new mm(O),y=new xf(L),St=new im(L,y),Y=new _m(L,y,ue,St),ht=new ym(L,Y,y,St,ue),B=new Mm(L,xt,Zt),it=new am(Bt),at=new U0(O,P,Dt,xt,St,it),yt=new ng(O,Bt),ft=new B0,K=new W0(Dt),bt=new nm(O,P,ct,ht,g,c),vt=new J0(O,ht,xt),At=new ig(L,ue,xt,ct),j=new sm(L,Dt,ue),rt=new xm(L,Dt,ue),ue.programs=at.programs,O.capabilities=xt,O.extensions=Dt,O.properties=Bt,O.renderLists=ft,O.shadowMap=vt,O.state=ct,O.info=ue}x!==un&&(H=new Sm(x,e.width,e.height,o,s,r));let lt=new el(O,L);this.xr=lt,this.getContext=function(){return L},this.getContextAttributes=function(){return L.getContextAttributes()},this.forceContextLoss=function(){let b=Dt.get("WEBGL_lose_context");b&&b.loseContext()},this.forceContextRestore=function(){let b=Dt.get("WEBGL_lose_context");b&&b.restoreContext()},this.getPixelRatio=function(){return nt},this.setPixelRatio=function(b){b===void 0||b===nt||(nt=b,this.setSize(et,st,!1))},this.getSize=function(b){return b.set(et,st)},this.setSize=function(b,W,tt=!0){if(lt.isPresenting){Qt("WebGLRenderer: Can't change size while VR device is presenting.");return}et=b,st=W,e.width=Math.floor(b*nt),e.height=Math.floor(W*nt),tt===!0&&(e.style.width=b+"px",e.style.height=W+"px"),H!==null&&H.setSize(e.width,e.height),this.setViewport(0,0,b,W)},this.getDrawingBufferSize=function(b){return b.set(et*nt,st*nt).floor()},this.setDrawingBufferSize=function(b,W,tt){et=b,st=W,nt=tt,e.width=Math.floor(b*tt),e.height=Math.floor(W*tt),H!==null&&H.setSize(e.width,e.height),this.setViewport(0,0,b,W)},this.setEffects=function(b){if(x===un){Jt("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(b){for(let W=0;W<b.length;W++)if(b[W].isOutputPass===!0){Qt("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}H.setEffects(b||[])},this.getCurrentViewport=function(b){return b.copy(X)},this.getViewport=function(b){return b.copy(ot)},this.setViewport=function(b,W,tt,Z){b.isVector4?ot.set(b.x,b.y,b.z,b.w):ot.set(b,W,tt,Z),ct.viewport(X.copy(ot).multiplyScalar(Yt()).round())},this.getScissor=function(b){return b.copy(Mt)},this.setScissor=function(b,W,tt,Z){b.isVector4?Mt.set(b.x,b.y,b.z,b.w):Mt.set(b,W,tt,Z),ct.scissor(V.copy(Mt).multiplyScalar(Yt()).round())},this.getScissorTest=function(){return Rt},this.setScissorTest=function(b){ct.setScissorTest(Rt=b)},this.setOpaqueSort=function(b){ut=b},this.setTransparentSort=function(b){_t=b},this.getClearColor=function(b){return b.copy(bt.getClearColor())},this.setClearColor=function(){bt.setClearColor(...arguments)},this.getClearAlpha=function(){return bt.getClearAlpha()},this.setClearAlpha=function(){bt.setClearAlpha(...arguments)},this.clear=function(b=!0,W=!0,tt=!0){let Z=0;if(b){let $=!1;if(G!==null){let Et=G.texture.format;$=d.has(Et)}if($){let Et=G.texture.type,Gt=f.has(Et),Ct=bt.getClearColor(),Lt=bt.getClearAlpha(),Xt=Ct.r,Kt=Ct.g,_e=Ct.b;Gt?(M[0]=Xt,M[1]=Kt,M[2]=_e,M[3]=Lt,L.clearBufferuiv(L.COLOR,0,M)):(A[0]=Xt,A[1]=Kt,A[2]=_e,A[3]=Lt,L.clearBufferiv(L.COLOR,0,A))}else Z|=L.COLOR_BUFFER_BIT}W&&(Z|=L.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),tt&&(Z|=L.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),Z!==0&&L.clear(Z)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(b){b.setRenderer(this),R=b},this.dispose=function(){e.removeEventListener("webglcontextlost",$t,!1),e.removeEventListener("webglcontextrestored",zt,!1),e.removeEventListener("webglcontextcreationerror",It,!1),H!==null&&H.dispose(),bt.dispose(),ft.dispose(),K.dispose(),Zt.dispose(),Bt.dispose(),P.dispose(),ht.dispose(),Y.dispose(),St.dispose(),At.dispose(),at.dispose(),lt.dispose(),lt.removeEventListener("sessionstart",fl),lt.removeEventListener("sessionend",dl),Ii.stop()};function $t(b){b.preventDefault(),zc("WebGLRenderer: Context Lost."),U=!0}function zt(){zc("WebGLRenderer: Context Restored."),U=!1;let b=ue.autoReset,W=vt.enabled,tt=vt.autoUpdate,Z=vt.needsUpdate,$=vt.type;qt(),ue.autoReset=b,vt.enabled=W,vt.autoUpdate=tt,vt.needsUpdate=Z,vt.type=$}function It(b){Jt("WebGLRenderer: A WebGL context could not be created. Reason: ",b.statusMessage)}function oe(b){let W=b.target;W.removeEventListener("dispose",oe),ze(W)}function ze(b){Rn(b),Bt.remove(b)}function Rn(b){let W=Bt.get(b).programs;W!==void 0&&(W.forEach(function(tt){at.releaseProgram(tt)}),(b.isShaderMaterial||b.isNodeMaterial)&&at.releaseShaderCache(b))}this.renderBufferDirect=function(b,W,tt,Z,$,Et){W===null&&(W=ge);let Gt=$.isMesh&&$.matrixWorld.determinantAffine()<0,Ct=Au(b,W,tt,Z,$);ct.setMaterial(Z,Gt);let Lt=tt.index,Xt=1;if(Z.wireframe===!0){if(Lt=Y.getWireframeAttribute(tt),Lt===void 0)return;Xt=2}let Kt=tt.drawRange,_e=tt.attributes.position,Vt=Kt.start*Xt,fe=(Kt.start+Kt.count)*Xt;Et!==null&&(Vt=Math.max(Vt,Et.start*Xt),fe=Math.min(fe,(Et.start+Et.count)*Xt)),Lt!==null?(Vt=Math.max(Vt,0),fe=Math.min(fe,Lt.count)):_e!=null&&(Vt=Math.max(Vt,0),fe=Math.min(fe,_e.count));let Oe=fe-Vt;if(Oe<0||Oe===1/0)return;St.setup($,Z,Ct,tt,Lt);let Ee,Ae=j;if(Lt!==null&&(Ee=y.get(Lt),Ae=rt,Ae.setIndex(Ee)),$.isMesh)Z.wireframe===!0?(ct.setLineWidth(Z.wireframeLinewidth*Yt()),Ae.setMode(L.LINES)):Ae.setMode(L.TRIANGLES);else if($.isLine){let $e=Z.linewidth;$e===void 0&&($e=1),ct.setLineWidth($e*Yt()),$.isLineSegments?Ae.setMode(L.LINES):$.isLineLoop?Ae.setMode(L.LINE_LOOP):Ae.setMode(L.LINE_STRIP)}else $.isPoints?Ae.setMode(L.POINTS):$.isSprite&&Ae.setMode(L.TRIANGLES);if($.isBatchedMesh)if(Dt.get("WEBGL_multi_draw"))Ae.renderMultiDraw($._multiDrawStarts,$._multiDrawCounts,$._multiDrawCount);else{let $e=$._multiDrawStarts,kt=$._multiDrawCounts,nn=$._multiDrawCount,Se=Lt?y.get(Lt).bytesPerElement:1,Pi=Bt.get(Z).currentProgram.getUniforms();for(let Ke=0;Ke<nn;Ke++)Pi.setValue(L,"_gl_DrawID",Ke),Ae.render($e[Ke]/Se,kt[Ke])}else if($.isInstancedMesh)Ae.renderInstances(Vt,Oe,$.count);else if(tt.isInstancedBufferGeometry){let $e=tt._maxInstanceCount!==void 0?tt._maxInstanceCount:1/0,kt=Math.min(tt.instanceCount,$e);Ae.renderInstances(Vt,Oe,kt)}else Ae.render(Vt,Oe)};function ul(b,W,tt,Z){R!==null&&b.isNodeMaterial&&R.setObject(Z,b),Ot===!0&&it.setState(b,tt,!1),b.transparent===!0&&b.side===hn&&b.forceSinglePass===!1?(b.side=Je,b.needsUpdate=!0,Ls(b,W,Z),b.side=On,b.needsUpdate=!0,Ls(b,W,Z),b.side=hn):Ls(b,W,Z)}this.compile=function(b,W,tt=null){tt===null&&(tt=b),R!==null&&R.renderStart(b,W,tt),S=K.get(tt),S.init(W),E.push(S),tt.traverseVisible(function($){$.isLight&&$.layers.test(W.layers)&&(S.pushLight($),$.castShadow&&S.pushShadow($))}),b!==tt&&b.traverseVisible(function($){$.isLight&&$.layers.test(W.layers)&&(S.pushLight($),$.castShadow&&S.pushShadow($))}),S.setupLights(),R!==null&&R.updateLights(S.state.lightsArray),se=this.localClippingEnabled,Ot=it.init(this.clippingPlanes,se),Ot===!0&&it.setGlobalState(this.clippingPlanes,W),R!==null&&vt.render(S.state.shadowsArray,tt,W);let Z=new Set;return b.traverse(function($){if(!($.isMesh||$.isPoints||$.isLine||$.isSprite))return;let Et=$.material;if(Et)if(Array.isArray(Et))for(let Gt=0;Gt<Et.length;Gt++){let Ct=Et[Gt];ul(Ct,tt,W,$),Z.add(Ct)}else ul(Et,tt,W,$),Z.add(Et)}),S=E.pop(),R!==null&&R.renderEnd(),Z},this.compileAsync=function(b,W,tt=null){let Z=this.compile(b,W,tt);return new Promise($=>{function Et(){if(Z.forEach(function(Gt){let Lt=Bt.get(Gt).currentProgram;(Lt===void 0||Lt.isReady())&&Z.delete(Gt)}),Z.size===0){$(b);return}setTimeout(Et,10)}Dt.get("KHR_parallel_shader_compile")!==null?Et():setTimeout(Et,10)})};let No=null;function Tu(b){No&&No(b)}function fl(){Ii.stop()}function dl(){Ii.start()}let Ii=new nu;Ii.setAnimationLoop(Tu),typeof self<"u"&&Ii.setContext(self),this.setAnimationLoop=function(b){No=b,lt.setAnimationLoop(b),b===null?Ii.stop():Ii.start()},lt.addEventListener("sessionstart",fl),lt.addEventListener("sessionend",dl),this.render=function(b,W){if(W!==void 0&&W.isCamera!==!0){Jt("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(U===!0)return;R!==null&&R.renderStart(b,W);let tt=lt.enabled===!0&&lt.isPresenting===!0,Z=H!==null&&(G===null||tt)&&H.begin(O,G);if(b.matrixWorldAutoUpdate===!0&&b.updateMatrixWorld(),W.parent===null&&W.matrixWorldAutoUpdate===!0&&W.updateMatrixWorld(),lt.enabled===!0&&lt.isPresenting===!0&&(H===null||H.isCompositing()===!1)&&(lt.cameraAutoUpdate===!0&&lt.updateCamera(W),W=lt.getCamera()),b.isScene===!0&&b.onBeforeRender(O,b,W,G),S=K.get(b,E.length),S.init(W),S.state.textureUnits=Zt.getTextureUnits(),E.push(S),Wt.multiplyMatrices(W.projectionMatrix,W.matrixWorldInverse),W.isArrayCamera?wt.setFromArrayCamera(W):pt.setFromProjectionMatrix(Wt,Sn,W.reversedDepth),se=this.localClippingEnabled,Ot=it.init(this.clippingPlanes,se),I=ft.get(b,_.length),I.init(),_.push(I),this.info.render.frame++,lt.enabled===!0&&lt.isPresenting===!0){let Gt=O.xr.getDepthSensingMesh();Gt!==null&&Uo(Gt,W,-1/0,O.sortObjects)}Uo(b,W,0,O.sortObjects),I.finish(),R!==null&&R.updateLights(S.state.lightsArray),O.sortObjects===!0&&I.sort(ut,_t),Te=lt.enabled===!1||lt.isPresenting===!1||lt.hasDepthSensing()===!1,Te&&bt.addToRenderList(I,b),this.info.autoReset===!0&&this.info.reset(),Ot===!0&&it.beginShadows();let $=S.state.shadowsArray;if(vt.render($,b,W),Ot===!0&&it.endShadows(),(Z&&H.hasRenderPass())===!1){let Gt=I.opaque,Ct=I.transmissive;if(S.setupLights(),W.isArrayCamera){let Lt=W.cameras;if(Ct.length>0)for(let Xt=0,Kt=Lt.length;Xt<Kt;Xt++){let _e=Lt[Xt];ml(Gt,Ct,b,_e)}Te&&bt.render(b);for(let Xt=0,Kt=Lt.length;Xt<Kt;Xt++){let _e=Lt[Xt];pl(I,b,_e,_e.viewport)}}else Ct.length>0&&ml(Gt,Ct,b,W),Te&&bt.render(b),pl(I,b,W)}G!==null&&F===0&&(Zt.updateMultisampleRenderTarget(G),Zt.updateRenderTargetMipmap(G)),Z&&H.end(O),b.isScene===!0&&b.onAfterRender(O,b,W),St.resetDefaultState(),N=-1,z=null,E.pop(),E.length>0?(S=E[E.length-1],Zt.setTextureUnits(S.state.textureUnits),Ot===!0&&it.setGlobalState(O.clippingPlanes,S.state.camera)):S=null,_.pop(),_.length>0?I=_[_.length-1]:I=null,R!==null&&R.renderEnd()};function Uo(b,W,tt,Z){if(b.visible===!1)return;if(b.layers.test(W.layers)){if(b.isGroup)tt=b.renderOrder;else if(b.isLOD)b.autoUpdate===!0&&b.update(W);else if(b.isLight)S.pushLight(b),b.castShadow&&S.pushShadow(b);else if(b.isSprite){let Gt=W.isArrayCamera?wt:pt;if(!b.frustumCulled||b.intersectsFrustum(Gt)){Z&&Me.setFromMatrixPosition(b.matrixWorld).applyMatrix4(Wt);let Ct=ht.update(b),Lt=b.material;Lt.visible&&I.push(b,Ct,Lt,tt,Me.z,null,W)}}else if(b.isMesh||b.isLine||b.isPoints){let Gt=W.isArrayCamera?wt:pt;if(!b.frustumCulled||b.intersectsFrustum(Gt)){let Ct=ht.update(b),Lt=b.material;if(Z&&(b.boundingSphere!==void 0?(b.boundingSphere===null&&b.computeBoundingSphere(),Me.copy(b.boundingSphere.center)):(Ct.boundingSphere===null&&Ct.computeBoundingSphere(),Me.copy(Ct.boundingSphere.center)),Me.applyMatrix4(b.matrixWorld).applyMatrix4(Wt)),Array.isArray(Lt)){let Xt=Ct.groups;for(let Kt=0,_e=Xt.length;Kt<_e;Kt++){let Vt=Xt[Kt],fe=Lt[Vt.materialIndex];fe&&fe.visible&&I.push(b,Ct,fe,tt,Me.z,Vt,W)}}else Lt.visible&&I.push(b,Ct,Lt,tt,Me.z,null,W)}}}let Et=b.children;for(let Gt=0,Ct=Et.length;Gt<Ct;Gt++)Uo(Et[Gt],W,tt,Z)}function pl(b,W,tt,Z){let{opaque:$,transmissive:Et,transparent:Gt}=b;S.setupLightsView(tt),Ot===!0&&it.setGlobalState(O.clippingPlanes,tt),Z&&ct.viewport(X.copy(Z)),$.length>0&&Er($,W,tt),Et.length>0&&Er(Et,W,tt),Gt.length>0&&Er(Gt,W,tt),ct.buffers.depth.setTest(!0),ct.buffers.depth.setMask(!0),ct.buffers.color.setMask(!0),ct.setPolygonOffset(!1)}function ml(b,W,tt,Z){if((tt.isScene===!0?tt.overrideMaterial:null)!==null)return;if(S.state.transmissionRenderTarget[Z.id]===void 0){let Vt=Dt.has("EXT_color_buffer_half_float")||Dt.has("EXT_color_buffer_float");S.state.transmissionRenderTarget[Z.id]=new gn(1,1,{generateMipmaps:!0,type:Vt?zn:un,minFilter:li,samples:Math.max(4,xt.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:xe.workingColorSpace})}let Et=S.state.transmissionRenderTarget[Z.id],Gt=Z.viewport||X;Et.setSize(Gt.z*O.transmissionResolutionScale,Gt.w*O.transmissionResolutionScale);let Ct=O.getRenderTarget(),Lt=O.getActiveCubeFace(),Xt=O.getActiveMipmapLevel();O.setRenderTarget(Et),O.getClearColor(k),q=O.getClearAlpha(),q<1&&O.setClearColor(16777215,.5),O.clear(),Te&&bt.render(tt);let Kt=O.toneMapping;O.toneMapping=Jn;let _e=Z.viewport;if(Z.viewport!==void 0&&(Z.viewport=void 0),S.setupLightsView(Z),Ot===!0&&it.setGlobalState(O.clippingPlanes,Z),Er(b,tt,Z),Zt.updateMultisampleRenderTarget(Et),Zt.updateRenderTargetMipmap(Et),Dt.has("WEBGL_multisampled_render_to_texture")===!1){let Vt=!1;for(let fe=0,Oe=W.length;fe<Oe;fe++){let Ee=W[fe],{object:Ae,geometry:$e,material:kt,group:nn}=Ee;if(kt.side===hn&&Ae.layers.test(Z.layers)){let Se=kt.side;kt.side=Je,kt.needsUpdate=!0,gl(Ae,tt,Z,$e,kt,nn),kt.side=Se,kt.needsUpdate=!0,Vt=!0}}Vt===!0&&(Zt.updateMultisampleRenderTarget(Et),Zt.updateRenderTargetMipmap(Et))}O.setRenderTarget(Ct,Lt,Xt),O.setClearColor(k,q),_e!==void 0&&(Z.viewport=_e),O.toneMapping=Kt}function Er(b,W,tt){let Z=W.isScene===!0?W.overrideMaterial:null;for(let $=0,Et=b.length;$<Et;$++){let Gt=b[$],{object:Ct,geometry:Lt,group:Xt}=Gt,Kt=Gt.material;Kt.allowOverride===!0&&Z!==null&&(Kt=Z),Ct.layers.test(tt.layers)&&gl(Ct,W,tt,Lt,Kt,Xt)}}function gl(b,W,tt,Z,$,Et){R!==null&&$.isNodeMaterial&&R.setObject(b,$),b.onBeforeRender(O,W,tt,Z,$,Et),b.modelViewMatrix.multiplyMatrices(tt.matrixWorldInverse,b.matrixWorld),b.normalMatrix.getNormalMatrix(b.modelViewMatrix),$.onBeforeRender(O,W,tt,Z,b,Et),$.transparent===!0&&$.side===hn&&$.forceSinglePass===!1?($.side=Je,$.needsUpdate=!0,O.renderBufferDirect(tt,W,Z,$,b,Et),$.side=On,$.needsUpdate=!0,O.renderBufferDirect(tt,W,Z,$,b,Et),$.side=hn):O.renderBufferDirect(tt,W,Z,$,b,Et),b.onAfterRender(O,W,tt,Z,$,Et)}function _l(b){let W=0;for(let tt of b)tt.texture!==null&&W++;return W}function Ls(b,W,tt){W.isScene!==!0&&(W=ge);let Z=Bt.get(b),$=S.state.lights,Et=S.state.shadowsArray,Gt=$.state.version,Ct=at.getParameters(b,$.state,Et,W,tt,S.state.lightProbeGridArray),Lt=at.getProgramCacheKey(Ct),Xt=Z.programs;Z.environment=b.isMeshStandardMaterial||b.isMeshLambertMaterial||b.isMeshPhongMaterial?W.environment:null,Z.fog=W.fog;let Kt=b.isMeshStandardMaterial||b.isMeshLambertMaterial&&!b.envMap||b.isMeshPhongMaterial&&!b.envMap;Z.envMap=P.get(b.envMap||Z.environment,Kt),Z.envMapRotation=Z.environment!==null&&b.envMap===null?W.environmentRotation:b.envMapRotation,Xt===void 0&&(b.addEventListener("dispose",oe),Xt=new Map,Z.programs=Xt,Z.programVariants=new Map);let _e=Xt.get(Lt);if(_e!==void 0){if(Z.currentProgram===_e&&Z.lightsStateVersion===Gt)return vl(b,Ct),_e}else Ct.uniforms=at.getUniforms(b),R!==null&&b.isNodeMaterial&&R.build(b,tt,Ct),b.onBeforeCompile(Ct,O),_e=at.acquireProgram(Ct,Lt),Xt.set(Lt,_e),Z.uniforms=Ct.uniforms;let Vt=Z.uniforms;return(!b.isShaderMaterial&&!b.isRawShaderMaterial||b.clipping===!0)&&(Vt.clippingPlanes=it.uniform),vl(b,Ct),Z.needsLights=Cu(b),Z.lightsStateVersion=Gt,Z.needsLights&&(Vt.ambientLightColor.value=$.state.ambient,Vt.sunLights.value=$.state.sun,Vt.sunLightShadows.value=$.state.sunShadow,Vt.directionalLights.value=$.state.directional,Vt.directionalLightShadows.value=$.state.directionalShadow,Vt.spotLights.value=$.state.spot,Vt.spotLightShadows.value=$.state.spotShadow,Vt.rectAreaLights.value=$.state.rectArea,Vt.ltc_1.value=$.state.rectAreaLTC1,Vt.ltc_2.value=$.state.rectAreaLTC2,Vt.pointLights.value=$.state.point,Vt.pointLightShadows.value=$.state.pointShadow,Vt.hemisphereLights.value=$.state.hemi,Vt.sunShadowMatrix.value=$.state.sunShadowMatrix,Vt.sunShadowCascade.value=$.state.sunShadowCascade,Vt.directionalShadowMatrix.value=$.state.directionalShadowMatrix,Vt.spotLightMatrix.value=$.state.spotLightMatrix,Vt.spotLightMap.value=$.state.spotLightMap,Vt.pointShadowMatrix.value=$.state.pointShadowMatrix),Z.numLightProbeGrids=_l(S.state.lightProbeGridArray),Z.currentProgram=_e,Z.uniformsList=null,_e}function wu(b,W,tt,Z,$){let Et=Bt.get(b),Gt=Et.currentProgram.id+","+Z+","+$,Ct=Et.programVariants.get(Gt);return Ct===void 0?(Ct=Ls(b,W,tt),Et.programVariants.set(Gt,Ct)):(Et.currentProgram=Ct,Et.uniformsList=null,Et.outputColorSpace=Z,Et.toneMapping=$),Ct}function xl(b){if(b.uniformsList===null){let W=b.currentProgram.getUniforms();b.uniformsList=bs.seqWithValue(W.seq,b.uniforms)}return b.uniformsList}function vl(b,W){let tt=Bt.get(b);tt.outputColorSpace=W.outputColorSpace,tt.batching=W.batching,tt.batchingColor=W.batchingColor,tt.instancing=W.instancing,tt.instancingColor=W.instancingColor,tt.instancingMorph=W.instancingMorph,tt.skinning=W.skinning,tt.morphTargets=W.morphTargets,tt.morphNormals=W.morphNormals,tt.morphColors=W.morphColors,tt.morphTargetsCount=W.morphTargetsCount,tt.numClippingPlanes=W.numClippingPlanes,tt.numIntersection=W.numClipIntersection,tt.vertexAlphas=W.vertexAlphas,tt.vertexTangents=W.vertexTangents,tt.toneMapping=W.toneMapping}function Au(b,W,tt,Z,$){W.isScene!==!0&&(W=ge),Zt.resetTextureUnits();let Et=W.fog,Gt=Z.isMeshStandardMaterial||Z.isMeshLambertMaterial||Z.isMeshPhongMaterial?W.environment:null,Ct=G===null?O.outputColorSpace:G.isXRRenderTarget===!0?G.texture.colorSpace:xe.workingColorSpace,Lt=Z.isMeshStandardMaterial||Z.isMeshLambertMaterial&&!Z.envMap||Z.isMeshPhongMaterial&&!Z.envMap,Xt=P.get(Z.envMap||Gt,Lt),Kt=Z.vertexColors===!0&&!!tt.attributes.color&&tt.attributes.color.itemSize===4,_e=!!tt.attributes.tangent&&(!!Z.normalMap||Z.anisotropy>0),Vt=!!tt.morphAttributes.position,fe=!!tt.morphAttributes.normal,Oe=!!tt.morphAttributes.color,Ee=Jn;Z.toneMapped&&(G===null||G.isXRRenderTarget===!0)&&(Ee=O.toneMapping);let Ae=tt.morphAttributes.position||tt.morphAttributes.normal||tt.morphAttributes.color,$e=Ae!==void 0?Ae.length:0,kt=Bt.get(Z),nn=S.state.lights;if(Ot===!0&&(se===!0||b!==z)){let Le=b===z&&Z.id===N;it.setState(Z,b,Le)}let Se=!1,Pi=!1;Z.version===kt.__version?kt.needsLights&&kt.lightsStateVersion!==nn.state.version||$.isBatchedMesh&&kt.batching===!1||!$.isBatchedMesh&&kt.batching===!0||$.isBatchedMesh&&kt.batchingColor===!0&&$._colorsTexture===null||$.isBatchedMesh&&kt.batchingColor===!1&&$._colorsTexture!==null||$.isInstancedMesh&&kt.instancing===!1||!$.isInstancedMesh&&kt.instancing===!0||$.isSkinnedMesh&&kt.skinning===!1||!$.isSkinnedMesh&&kt.skinning===!0||$.isInstancedMesh&&kt.instancingColor===!0&&$.instanceColor===null||$.isInstancedMesh&&kt.instancingColor===!1&&$.instanceColor!==null||$.isInstancedMesh&&kt.instancingMorph===!0&&$.morphTexture===null||$.isInstancedMesh&&kt.instancingMorph===!1&&$.morphTexture!==null||kt.envMap!==Xt||Z.fog===!0&&kt.fog!==Et||kt.numClippingPlanes!==void 0&&(kt.numClippingPlanes!==it.numPlanes||kt.numIntersection!==it.numIntersection)||kt.vertexAlphas!==Kt||kt.vertexTangents!==_e||kt.morphTargets!==Vt||kt.morphNormals!==fe||kt.morphColors!==Oe||kt.morphTargetsCount!==$e||kt.numLightProbeGrids!==_l(S.state.lightProbeGridArray)?Se=!0:(kt.outputColorSpace!==Ct||kt.toneMapping!==Ee)&&(Pi=!0):(Se=!0,kt.__version=Z.version);let Ke=kt.currentProgram;(Se===!0||Pi===!0)&&(Ke=Pi===!0?wu(Z,W,$,Ct,Ee):Ls(Z,W,$),R&&Z.isNodeMaterial&&R.onUpdateProgram(Z,Ke,kt));let Cr=!1,di=!1,Li=!1,ye=Ke.getUniforms(),Xe=kt.uniforms;if(ct.useProgram(Ke.program)&&(Cr=!0,di=!0,Li=!0),Z.id!==N&&(N=Z.id,di=!0),Cr||z!==b){ct.buffers.depth.getReversed()&&b.reversedDepth!==!0&&(b._reversedDepth=!0,b.updateProjectionMatrix()),ye.setValue(L,"projectionMatrix",b.projectionMatrix),ye.setValue(L,"viewMatrix",b.matrixWorldInverse);let ke=ye.map.cameraPosition;ke!==void 0&&ke.setValue(L,be.setFromMatrixPosition(b.matrixWorld)),xt.logarithmicDepthBuffer&&ye.setValue(L,"logDepthBufFC",2/(Math.log(b.far+1)/Math.LN2)),(Z.isMeshPhongMaterial||Z.isMeshToonMaterial||Z.isMeshLambertMaterial||Z.isMeshBasicMaterial||Z.isMeshStandardMaterial||Z.isShaderMaterial)&&ye.setValue(L,"isOrthographic",b.isOrthographicCamera===!0),z!==b&&(z=b,di=!0,Li=!0)}if(kt.needsLights&&(nn.state.sunShadowMap.length>0&&ye.setValue(L,"sunShadowMap",nn.state.sunShadowMap,Zt),nn.state.directionalShadowMap.length>0&&ye.setValue(L,"directionalShadowMap",nn.state.directionalShadowMap,Zt),nn.state.spotShadowMap.length>0&&ye.setValue(L,"spotShadowMap",nn.state.spotShadowMap,Zt),nn.state.pointShadowMap.length>0&&ye.setValue(L,"pointShadowMap",nn.state.pointShadowMap,Zt)),$.isSkinnedMesh){ye.setOptional(L,$,"bindMatrix"),ye.setOptional(L,$,"bindMatrixInverse");let Le=$.skeleton;Le&&(Le.boneTexture===null&&Le.computeBoneTexture(),ye.setValue(L,"boneTexture",Le.boneTexture,Zt))}$.isBatchedMesh&&(ye.setOptional(L,$,"batchingTexture"),ye.setValue(L,"batchingTexture",$._matricesTexture,Zt),ye.setOptional(L,$,"batchingIdTexture"),ye.setValue(L,"batchingIdTexture",$._indirectTexture,Zt),ye.setOptional(L,$,"batchingColorTexture"),$._colorsTexture!==null&&ye.setValue(L,"batchingColorTexture",$._colorsTexture,Zt));let In=tt.morphAttributes;if((In.position!==void 0||In.normal!==void 0||In.color!==void 0)&&B.update($,tt,Ke),(di||kt.receiveShadow!==$.receiveShadow)&&(kt.receiveShadow=$.receiveShadow,ye.setValue(L,"receiveShadow",$.receiveShadow)),(Z.isMeshStandardMaterial||Z.isMeshLambertMaterial||Z.isMeshPhongMaterial)&&Z.envMap===null&&W.environment!==null&&(Xe.envMapIntensity.value=W.environmentIntensity),Xe.dfgLUT!==void 0&&(Xe.dfgLUT.value=rg()),di){if(ye.setValue(L,"toneMappingExposure",O.toneMappingExposure),kt.needsLights&&Eu(Xe,Li),Et&&Z.fog===!0&&yt.refreshFogUniforms(Xe,Et),yt.refreshMaterialUniforms(Xe,Z,nt,st,S.state.transmissionRenderTarget[b.id]),kt.needsLights&&kt.numLightProbeGrids>0){let Le=v,ke=0;for(let Hn of S.state.lightProbeGridArray)Hn.texture!==null&&(Le.textures[ke]=Hn.texture,Le.min[ke]=Hn.boundingBox.min,Le.max[ke]=Hn.boundingBox.max,Le.resolution[ke]=Hn.resolution,Le.intensity[ke]=Hn.intensity,ke++);for(let Hn in Le)Le[Hn].length=ke;Xe.probesSH.value=Le.textures,Xe.probesMin.value=Le.min,Xe.probesMax.value=Le.max,Xe.probesResolution.value=Le.resolution,Xe.probesIntensity.value=Le.intensity}bs.upload(L,xl(kt),Xe,Zt)}if(Z.isShaderMaterial&&Z.uniformsNeedUpdate===!0&&(bs.upload(L,xl(kt),Xe,Zt),Z.uniformsNeedUpdate=!1),Z.isSpriteMaterial&&ye.setValue(L,"center",$.center),ye.setValue(L,"modelViewMatrix",$.modelViewMatrix),ye.setValue(L,"normalMatrix",$.normalMatrix),ye.setValue(L,"modelMatrix",$.matrixWorld),Z.uniformsGroups!==void 0){let Le=Z.uniformsGroups;for(let ke=0,Hn=Le.length;ke<Hn;ke++){let yl=Le[ke];At.update(yl,Ke),At.bind(yl,Ke)}}return Ke}function Eu(b,W){b.ambientLightColor.needsUpdate=W,b.sunLights.needsUpdate=W,b.sunLightShadows.needsUpdate=W,b.directionalLights.needsUpdate=W,b.directionalLightShadows.needsUpdate=W,b.pointLights.needsUpdate=W,b.pointLightShadows.needsUpdate=W,b.spotLights.needsUpdate=W,b.spotLightShadows.needsUpdate=W,b.rectAreaLights.needsUpdate=W,b.hemisphereLights.needsUpdate=W}function Cu(b){return b.isMeshLambertMaterial||b.isMeshToonMaterial||b.isMeshPhongMaterial||b.isMeshStandardMaterial||b.isShadowMaterial||b.isShaderMaterial&&b.lights===!0}this.getActiveCubeFace=function(){return D},this.getActiveMipmapLevel=function(){return F},this.getRenderTarget=function(){return G},this.setRenderTargetTextures=function(b,W,tt){let Z=Bt.get(b);Z.__autoAllocateDepthBuffer=b.resolveDepthBuffer===!1,Z.__autoAllocateDepthBuffer===!1&&(Z.__useRenderToTexture=!1),Bt.get(b.texture).__webglTexture=W,Bt.get(b.depthTexture).__webglTexture=Z.__autoAllocateDepthBuffer?void 0:tt,Z.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(b,W){let tt=Bt.get(b);tt.__webglFramebuffer=W,tt.__useDefaultFramebuffer=W===void 0},this.setRenderTarget=function(b,W=0,tt=0){G=b,D=W,F=tt;let Z=null,$=!1,Et=!1;if(b){let Ct=Bt.get(b);if(Ct.__useDefaultFramebuffer!==void 0){ct.bindFramebuffer(L.FRAMEBUFFER,Ct.__webglFramebuffer),X.copy(b.viewport),V.copy(b.scissor),Q=b.scissorTest,ct.viewport(X),ct.scissor(V),ct.setScissorTest(Q),N=-1;return}else if(Ct.__webglFramebuffer===void 0)Zt.setupRenderTarget(b);else if(Ct.__hasExternalTextures)Zt.rebindTextures(b,Bt.get(b.texture).__webglTexture,Bt.get(b.depthTexture).__webglTexture);else if(b.depthBuffer){let Kt=b.depthTexture;if(Ct.__boundDepthTexture!==Kt){if(Kt!==null&&Bt.has(Kt)&&(b.width!==Kt.image.width||b.height!==Kt.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Zt.setupDepthRenderbuffer(b)}}let Lt=b.texture;(Lt.isData3DTexture||Lt.isDataArrayTexture||Lt.isCompressedArrayTexture)&&(Et=!0);let Xt=Bt.get(b).__webglFramebuffer;b.isWebGLCubeRenderTarget?(Array.isArray(Xt[W])?Z=Xt[W][tt]:Z=Xt[W],$=!0):b.samples>0&&Zt.useMultisampledRTT(b)===!1?Z=Bt.get(b).__webglMultisampledFramebuffer:Array.isArray(Xt)?Z=Xt[tt]:Z=Xt,X.copy(b.viewport),V.copy(b.scissor),Q=b.scissorTest}else X.copy(ot).multiplyScalar(nt).round(),V.copy(Mt).multiplyScalar(nt).round(),Q=Rt;if(tt!==0&&(Z=T),ct.bindFramebuffer(L.FRAMEBUFFER,Z)&&ct.drawBuffers(b,Z),ct.viewport(X),ct.scissor(V),ct.setScissorTest(Q),$){let Ct=Bt.get(b.texture);L.framebufferTexture2D(L.FRAMEBUFFER,L.COLOR_ATTACHMENT0,L.TEXTURE_CUBE_MAP_POSITIVE_X+W,Ct.__webglTexture,tt)}else if(Et){let Ct=W;for(let Lt=0;Lt<b.textures.length;Lt++){let Xt=Bt.get(b.textures[Lt]);L.framebufferTextureLayer(L.FRAMEBUFFER,L.COLOR_ATTACHMENT0+Lt,Xt.__webglTexture,tt,Ct)}}else if(b!==null&&tt!==0){let Ct=Bt.get(b.texture);L.framebufferTexture2D(L.FRAMEBUFFER,L.COLOR_ATTACHMENT0,L.TEXTURE_2D,Ct.__webglTexture,tt)}N=-1};function Ml(b){let W=Bt.get(b);return(W.__readFormat!==b.format||W.__readType!==b.type)&&(W.__readFormat=b.format,W.__readType=b.type,W.__formatReadable=xt.textureFormatReadable(b.format),W.__typeReadable=xt.textureTypeReadable(b.type)),W}this.readRenderTargetPixels=function(b,W,tt,Z,$,Et,Gt,Ct=0){if(!(b&&b.isWebGLRenderTarget)){Jt("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Lt=Bt.get(b).__webglFramebuffer;if(b.isWebGLCubeRenderTarget&&Gt!==void 0&&(Lt=Lt[Gt]),Array.isArray(Lt)&&(Lt=Lt[0]),Lt){let Xt=ct.getBoundFramebuffer(L.READ_FRAMEBUFFER);ct.bindFramebuffer(L.READ_FRAMEBUFFER,Lt);try{let Kt=b.textures[Ct],_e=Kt.format,Vt=Kt.type;b.textures.length>1&&L.readBuffer(L.COLOR_ATTACHMENT0+Ct);let fe=Ml(Kt);if(fe.__formatReadable===!1){Jt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(fe.__typeReadable===!1){Jt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}W>=0&&W<=b.width-Z&&tt>=0&&tt<=b.height-$&&L.readPixels(W,tt,Z,$,mt.convert(_e),mt.convert(Vt),Et)}finally{ct.bindFramebuffer(L.READ_FRAMEBUFFER,Xt)}}},this.readRenderTargetPixelsAsync=async function(b,W,tt,Z,$,Et,Gt,Ct=0){if(!(b&&b.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Lt=Bt.get(b).__webglFramebuffer;if(b.isWebGLCubeRenderTarget&&Gt!==void 0&&(Lt=Lt[Gt]),Array.isArray(Lt)&&(Lt=Lt[0]),Lt)if(W>=0&&W<=b.width-Z&&tt>=0&&tt<=b.height-$){let Xt=ct.getBoundFramebuffer(L.READ_FRAMEBUFFER);ct.bindFramebuffer(L.READ_FRAMEBUFFER,Lt);let Kt=b.textures[Ct],_e=Kt.format,Vt=Kt.type;b.textures.length>1&&L.readBuffer(L.COLOR_ATTACHMENT0+Ct);let fe=Ml(Kt);if(fe.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(fe.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let Oe=L.createBuffer();L.bindBuffer(L.PIXEL_PACK_BUFFER,Oe),L.bufferData(L.PIXEL_PACK_BUFFER,Et.byteLength,L.STREAM_READ),L.readPixels(W,tt,Z,$,mt.convert(_e),mt.convert(Vt),0),L.bindBuffer(L.PIXEL_PACK_BUFFER,null),ct.bindFramebuffer(L.READ_FRAMEBUFFER,Xt);let Ee=L.fenceSync(L.SYNC_GPU_COMMANDS_COMPLETE,0);return L.flush(),await Rh(L,Ee,4),L.bindBuffer(L.PIXEL_PACK_BUFFER,Oe),L.getBufferSubData(L.PIXEL_PACK_BUFFER,0,Et),L.bindBuffer(L.PIXEL_PACK_BUFFER,null),L.deleteBuffer(Oe),L.deleteSync(Ee),Et}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(b,W=null,tt=0){let Z=Math.pow(2,-tt),$=Math.floor(b.image.width*Z),Et=Math.floor(b.image.height*Z),Gt=W!==null?W.x:0,Ct=W!==null?W.y:0;Zt.setTexture2D(b,0),ct.activeTexture(L.TEXTURE0),L.copyTexSubImage2D(L.TEXTURE_2D,tt,0,0,Gt,Ct,$,Et),ct.unbindTexture()},this.copyTextureToTexture=function(b,W,tt=null,Z=null,$=0,Et=0){let Gt,Ct,Lt,Xt,Kt,_e,Vt,fe,Oe,Ee=b.isCompressedTexture?b.mipmaps[Et]:b.image;if(tt!==null)Gt=tt.max.x-tt.min.x,Ct=tt.max.y-tt.min.y,Lt=tt.isBox3?tt.max.z-tt.min.z:1,Xt=tt.min.x,Kt=tt.min.y,_e=tt.isBox3?tt.min.z:0;else{let ye=Math.pow(2,-$);Gt=Math.floor(b.width*ye),Ct=Math.floor(b.height*ye),b.isDataArrayTexture?Lt=Ee.depth:b.isData3DTexture?Lt=Math.floor(Ee.depth*ye):Lt=1,Xt=0,Kt=0,_e=0}Z!==null?(Vt=Z.x,fe=Z.y,Oe=Z.z):(Vt=0,fe=0,Oe=0);let Ae=mt.convert(W.format),$e=mt.convert(W.type),kt;W.isData3DTexture?(Zt.setTexture3D(W,0),kt=L.TEXTURE_3D):W.isDataArrayTexture||W.isCompressedArrayTexture?(Zt.setTexture2DArray(W,0),kt=L.TEXTURE_2D_ARRAY):(Zt.setTexture2D(W,0),kt=L.TEXTURE_2D),ct.activeTexture(L.TEXTURE0),ct.pixelStorei(L.UNPACK_FLIP_Y_WEBGL,W.flipY),ct.pixelStorei(L.UNPACK_PREMULTIPLY_ALPHA_WEBGL,W.premultiplyAlpha),ct.pixelStorei(L.UNPACK_ALIGNMENT,W.unpackAlignment);let nn=ct.getParameter(L.UNPACK_ROW_LENGTH),Se=ct.getParameter(L.UNPACK_IMAGE_HEIGHT),Pi=ct.getParameter(L.UNPACK_SKIP_PIXELS),Ke=ct.getParameter(L.UNPACK_SKIP_ROWS),Cr=ct.getParameter(L.UNPACK_SKIP_IMAGES);ct.pixelStorei(L.UNPACK_ROW_LENGTH,Ee.width),ct.pixelStorei(L.UNPACK_IMAGE_HEIGHT,Ee.height),ct.pixelStorei(L.UNPACK_SKIP_PIXELS,Xt),ct.pixelStorei(L.UNPACK_SKIP_ROWS,Kt),ct.pixelStorei(L.UNPACK_SKIP_IMAGES,_e);let di=b.isDataArrayTexture||b.isData3DTexture,Li=W.isDataArrayTexture||W.isData3DTexture;if(b.isDepthTexture){let ye=Bt.get(b),Xe=Bt.get(W),In=Bt.get(ye.__renderTarget),Le=Bt.get(Xe.__renderTarget);ct.bindFramebuffer(L.READ_FRAMEBUFFER,In.__webglFramebuffer),ct.bindFramebuffer(L.DRAW_FRAMEBUFFER,Le.__webglFramebuffer);for(let ke=0;ke<Lt;ke++)di&&(L.framebufferTextureLayer(L.READ_FRAMEBUFFER,L.COLOR_ATTACHMENT0,Bt.get(b).__webglTexture,$,_e+ke),L.framebufferTextureLayer(L.DRAW_FRAMEBUFFER,L.COLOR_ATTACHMENT0,Bt.get(W).__webglTexture,Et,Oe+ke)),L.blitFramebuffer(Xt,Kt,Xt+Gt,Kt+Ct,Vt,fe,Vt+Gt,fe+Ct,L.DEPTH_BUFFER_BIT,L.NEAREST);ct.bindFramebuffer(L.READ_FRAMEBUFFER,null),ct.bindFramebuffer(L.DRAW_FRAMEBUFFER,null)}else if($!==0||b.isRenderTargetTexture||Bt.has(b)){let ye=Bt.get(b),Xe=Bt.get(W);ct.bindFramebuffer(L.READ_FRAMEBUFFER,w),ct.bindFramebuffer(L.DRAW_FRAMEBUFFER,C);for(let In=0;In<Lt;In++)di?L.framebufferTextureLayer(L.READ_FRAMEBUFFER,L.COLOR_ATTACHMENT0,ye.__webglTexture,$,_e+In):L.framebufferTexture2D(L.READ_FRAMEBUFFER,L.COLOR_ATTACHMENT0,L.TEXTURE_2D,ye.__webglTexture,$),Li?L.framebufferTextureLayer(L.DRAW_FRAMEBUFFER,L.COLOR_ATTACHMENT0,Xe.__webglTexture,Et,Oe+In):L.framebufferTexture2D(L.DRAW_FRAMEBUFFER,L.COLOR_ATTACHMENT0,L.TEXTURE_2D,Xe.__webglTexture,Et),$!==0?L.blitFramebuffer(Xt,Kt,Xt+Gt,Kt+Ct,Vt,fe,Vt+Gt,fe+Ct,L.COLOR_BUFFER_BIT,L.NEAREST):Li?L.copyTexSubImage3D(kt,Et,Vt,fe,Oe+In,Xt,Kt,Gt,Ct):L.copyTexSubImage2D(kt,Et,Vt,fe,Xt,Kt,Gt,Ct);ct.bindFramebuffer(L.READ_FRAMEBUFFER,null),ct.bindFramebuffer(L.DRAW_FRAMEBUFFER,null)}else Li?b.isDataTexture||b.isData3DTexture?L.texSubImage3D(kt,Et,Vt,fe,Oe,Gt,Ct,Lt,Ae,$e,Ee.data):W.isCompressedArrayTexture?L.compressedTexSubImage3D(kt,Et,Vt,fe,Oe,Ee.width,Ee.height,Lt,Ae,Ee.data):L.texSubImage3D(kt,Et,Vt,fe,Oe,Gt,Ct,Lt,Ae,$e,Ee):b.isDataTexture?L.texSubImage2D(L.TEXTURE_2D,Et,Vt,fe,Gt,Ct,Ae,$e,Ee.data):b.isCompressedTexture?L.compressedTexSubImage2D(L.TEXTURE_2D,Et,Vt,fe,Ee.width,Ee.height,Ae,Ee.data):L.texSubImage2D(L.TEXTURE_2D,Et,Vt,fe,Gt,Ct,Ae,$e,Ee);ct.pixelStorei(L.UNPACK_ROW_LENGTH,nn),ct.pixelStorei(L.UNPACK_IMAGE_HEIGHT,Se),ct.pixelStorei(L.UNPACK_SKIP_PIXELS,Pi),ct.pixelStorei(L.UNPACK_SKIP_ROWS,Ke),ct.pixelStorei(L.UNPACK_SKIP_IMAGES,Cr),Et===0&&W.generateMipmaps===!0&&W.mipmapsAutoUpdate===!0&&L.generateMipmap(kt),ct.unbindTexture()},this.initRenderTarget=function(b){Bt.get(b).__webglFramebuffer===void 0&&Zt.setupRenderTarget(b)},this.initTexture=function(b){b.isCubeTexture?Zt.setTextureCube(b,0):b.isData3DTexture?Zt.setTexture3D(b,0):b.isDataArrayTexture||b.isCompressedArrayTexture?Zt.setTexture2DArray(b,0):Zt.setTexture2D(b,0),ct.unbindTexture()},this.resetState=function(){D=0,F=0,G=null,ct.reset(),St.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Sn}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorSpace=xe._getDrawingBufferColorSpace(t),e.unpackColorSpace=xe._getUnpackColorSpace()}};var le=Math.PI,ie=le*2,Ht=(i,t=0,e=1)=>i<t?t:i>e?e:i,Ft=(i,t,e)=>i+(t-i)*e,Nt=(i,t,e)=>{let n=Ht((e-i)/(t-i));return n*n*(3-2*n)};var ag=i=>i<=.04045?i/12.92:Math.pow((i+.055)/1.055,2.4),dt=i=>[1,3,5].map(t=>ag(parseInt(i.slice(t,t+2),16)/255)),ae=(i,t,e)=>[Ft(i[0],t[0],e),Ft(i[1],t[1],e),Ft(i[2],t[2],e)],jn=(i,t,e,n,s,r,a)=>Math.sqrt((i-n)*(i-n)+(t-s)*(t-s)+(e-r)*(e-r))-a,ve=(i,t,e,n,s,r,a,o,c)=>{i-=n,t-=s,e-=r;let l=i/a,h=t/o,p=e/c,u=Math.sqrt(l*l+h*h+p*p),m=l/a,g=h/o,x=p/c,d=Math.sqrt(m*m+g*g+x*x);return d<1e-9?-Math.min(a,o,c):u*(u-1)/d},Ie=(i,t,e,n,s,r,a,o,c,l,h=l)=>{let p=a-n,u=o-s,m=c-r,g=i-n,x=t-s,d=e-r,f=Ht((g*p+x*u+d*m)/(p*p+u*u+m*m)),M=g-p*f,A=x-u*f,v=d-m*f;return Math.sqrt(M*M+A*A+v*v)-(l+(h-l)*f)};var ee=(i,t,e)=>{let n=Math.max(e-Math.abs(i-t),0)/e;return Math.min(i,t)-n*n*e*.25},En=(i,t,e)=>-ee(-i,t,e),de=(i,t,e)=>-ee(-i,-t,e),kn=(i,t,e)=>{let n=Math.imul(i,374761393)+Math.imul(t,668265263)+Math.imul(e,2147483647)|0;return n=Math.imul(n^n>>>13,1274126177),((n^n>>>16)>>>0)/4294967296},Pe=(i,t,e)=>{let n=Math.floor(i),s=Math.floor(t),r=Math.floor(e),a=i-n,o=t-s,c=e-r;a=a*a*(3-2*a),o=o*o*(3-2*o),c=c*c*(3-2*c);let l=Ft;return l(l(l(kn(n,s,r),kn(n+1,s,r),a),l(kn(n,s+1,r),kn(n+1,s+1,r),a),o),l(l(kn(n,s,r+1),kn(n+1,s,r+1),a),l(kn(n,s+1,r+1),kn(n+1,s+1,r+1),a),o),c)*2-1},ws=(i,t,e)=>{let n=Math.floor(i),s=Math.floor(t),r=Math.floor(e),a=9;for(let o=-1;o<2;o++)for(let c=-1;c<2;c++)for(let l=-1;l<2;l++){let h=n+o,p=s+c,u=r+l,m=h+.15+.7*kn(h,p,u)-i,g=p+.15+.7*kn(h+51,p,u)-t,x=u+.15+.7*kn(h,p+77,u)-e,d=m*m+g*g+x*x;d<a&&(a=d)}return Math.sqrt(a)};function me(i,[t,e,n,s,r,a],o,{pinta:c,ao:l=18,uvR:h=120}={}){let p=Math.ceil((s-t)/o)+2,u=Math.ceil((r-e)/o)+2,m=Math.ceil((a-n)/o)+2,g=p*u,x=new Float32Array(g*m),d=4;for(let R=0;R<m;R+=d)for(let T=0;T<u;T+=d)for(let w=0;w<p;w+=d){let C=i(t+(w+1.5)*o,e+(T+1.5)*o,n+(R+1.5)*o),D=Math.abs(C)>o*d*1.3,F=Math.min(R+d,m),G=Math.min(T+d,u),N=Math.min(w+d,p);for(let z=R;z<F;z++)for(let X=T;X<G;X++)for(let V=w;V<N;V++)x[V+p*X+g*z]=D?C:i(t+V*o,e+X*o,n+z*o)}let f=new Int32Array(g*m).fill(-1),M=[],A=[],v=new Float32Array(8),I=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];for(let R=0;R<m-1;R++)for(let T=0;T<u-1;T++)for(let w=0;w<p-1;w++){let C=w+p*T+g*R,D=0;for(let X=0;X<8;X++)v[X]=x[C+(X&1)+(X>>1&1)*p+(X>>2)*g],v[X]<0&&D++;if(!D||D===8)continue;let F=0,G=0,N=0,z=0;for(let[X,V]of I)if(v[X]<0!=v[V]<0){let Q=v[X]/(v[X]-v[V]);F+=(X&1)+((V&1)-(X&1))*Q,G+=(X>>1&1)+((V>>1&1)-(X>>1&1))*Q,N+=(X>>2)+((V>>2)-(X>>2))*Q,z++}f[C]=M.length/3,M.push(t+(w+F/z)*o,e+(T+G/z)*o,n+(R+N/z)*o)}let S=(R,T,w,C,D)=>{R=f[R],T=f[T],w=f[w],C=f[C],!(R<0||T<0||w<0||C<0)&&(D?A.push(R,T,w,R,w,C):A.push(R,w,T,R,C,w))};for(let R=1;R<m-1;R++)for(let T=1;T<u-1;T++)for(let w=1;w<p-1;w++){let C=w+p*T+g*R,D=x[C]<0;D!==x[C+1]<0&&S(C,C-p,C-p-g,C-g,D),D!==x[C+p]<0&&S(C,C-g,C-g-1,C-1,D),D!==x[C+g]<0&&S(C,C-1,C-1-p,C-p,D)}let _=M.length/3,E=new Float32Array(_*3),H=new Float32Array(_*3),O=new Float32Array(_*2),U=o*.4;for(let R=0;R<_;R++){let T=M[R*3],w=M[R*3+1],C=M[R*3+2],D,F,G,N;for(let V=0;V<3;V++)if(D=i(T+U,w,C)-i(T-U,w,C),F=i(T,w+U,C)-i(T,w-U,C),G=i(T,w,C+U)-i(T,w,C-U),N=Math.sqrt(D*D+F*F+G*G)||1,V<2){let Q=Ht(i(T,w,C)/(N/(2*U)),-o*.6,o*.6);T-=D/N*Q,w-=F/N*Q,C-=G/N*Q}M[R*3]=T,M[R*3+1]=w,M[R*3+2]=C,D/=N,F/=N,G/=N,E[R*3]=D,E[R*3+1]=F,E[R*3+2]=G;let z=.62+.38*Ht(i(T+D*l,w+F*l,C+G*l)/l),X=c?c(T,w,C,D,F,G):[1,1,1];H[R*3]=X[0]*z,H[R*3+1]=X[1]*z,H[R*3+2]=X[2]*z,O[R*2]=Math.atan2(T,C)*h/150,O[R*2+1]=w/150}return pr(M,E,H,O,A)}var pr=(i,t,e,n,s)=>{let r=new wn,a=(o,c)=>new Ye(o instanceof Float32Array?o:new Float32Array(o),c);return r.setAttribute("position",a(i,3)),r.setAttribute("normal",a(t,3)),r.setAttribute("color",a(e,3)),r.setAttribute("uv",a(n,2)),r.setIndex(s),r},gt={s:(i,t)=>[i[0]-t[0],i[1]-t[1],i[2]-t[2]],m:(i,t)=>[i[0]+t[0],i[1]+t[1],i[2]+t[2]],e:(i,t)=>[i[0]*t,i[1]*t,i[2]*t],p:(i,t)=>i[0]*t[0]+i[1]*t[1]+i[2]*t[2],x:(i,t)=>[i[1]*t[2]-i[2]*t[1],i[2]*t[0]-i[0]*t[2],i[0]*t[1]-i[1]*t[0]],c:i=>Math.sqrt(i[0]*i[0]+i[1]*i[1]+i[2]*i[2]),n:i=>{let t=Math.sqrt(i[0]*i[0]+i[1]*i[1]+i[2]*i[2])||1;return[i[0]/t,i[1]/t,i[2]/t]},l:(i,t,e)=>[Ft(i[0],t[0],e),Ft(i[1],t[1],e),Ft(i[2],t[2],e)]};function qe(i,t){let e=[0];for(let c=1;c<i.length;c++)e.push(e[c-1]+gt.c(gt.s(i[c],i[c-1])));let n=e[e.length-1],s=i.length,r=c=>{let l=1;for(;l<s-1&&c>e[l];)l++;let h=(c-e[l-1])/(e[l]-e[l-1]||1);return gt.l(i[l-1],i[l],h)},a=[-1,-.5,0,.5,1],o=[1,2,3,2,1];return{L:n,em:c=>{let l=0,h=0,p=0;for(let u=0;u<5;u++){let m=r(c+a[u]*t);l+=m[0]*o[u],h+=m[1]*o[u],p+=m[2]*o[u]}return[l/9,h/9,p/9]}}}var Ue=class{constructor(t,{nu:e=18,nv:n=14,raio:s,pinta:r,capa:a=[1,1],de:o=0,ate:c=1}){let l=[],h=s(o,0),p=s(c,0),u=4;if(a[0])for(let f=0;f<u;f++){let M=f/u*le/2;l.push([o,-h*Math.cos(M)*a[0],Math.sin(M)])}for(let f=0;f<=e;f++)l.push([Ft(o,c,f/e),0,1]);if(a[1])for(let f=u-1;f>=0;f--){let M=f/u*le/2;l.push([c,p*Math.cos(M)*a[1],Math.sin(M)])}this.A=l,this.nv=n;let m=l.length*(n+1),g=new Float32Array(m*3),x=new Float32Array(m*2),d=[];this.R=new Float32Array(m),l.forEach(([f,,M],A)=>{let v=r(f);for(let I=0;I<=n;I++){let S=A*(n+1)+I;this.R[S]=s(f,I/n*ie)*M,g.set(v,S*3),x[S*2]=I/n*1.2,x[S*2+1]=f*1.6}});for(let f=0;f<l.length-1;f++)for(let M=0;M<n;M++){let A=f*(n+1)+M,v=A+n+1;d.push(A,A+1,v,A+1,v+1,v)}this.g=pr(new Float32Array(m*3),new Float32Array(m*3),g,x,d),this.malha=new jt(this.g,t),this.malha.frustumCulled=!1,this.malha.castShadow=this.malha.receiveShadow=!0}segue(t,e=[0,0,1],n=1){let s=this.g.attributes.position.array,r=this.g.attributes.normal.array,a=this.nv,o=this.A;for(let c=0;c<o.length;c++){let l=o[c][0]*t.L+o[c][1]*n,h=t.em(l),p=gt.n(gt.s(t.em(l+2),t.em(l-2))),u=gt.n(gt.x(p,e)),m=gt.x(u,p),g=Math.max(0,c-1),x=Math.min(o.length-1,c+1),d=(o[x][0]-o[g][0])*t.L+(o[x][1]-o[g][1])*n||1;for(let f=0;f<=a;f++){let M=c*(a+1)+f,A=f/a*ie,v=Math.cos(A),I=Math.sin(A),S=this.R[M]*n,_=m[0]*v+u[0]*I,E=m[1]*v+u[1]*I,H=m[2]*v+u[2]*I,O=Ht((this.R[x*(a+1)+f]-this.R[g*(a+1)+f])*n/d,-6,6),U=1/Math.sqrt(1+O*O);s[M*3]=h[0]+_*S,s[M*3+1]=h[1]+E*S,s[M*3+2]=h[2]+H*S,r[M*3]=(_-p[0]*O)*U,r[M*3+1]=(E-p[1]*O)*U,r[M*3+2]=(H-p[2]*O)*U}}this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=!0}},xn=class{constructor(t,e,n,s,r=!1){this.nu=e,this.nv=n,this.fecha=r;let a=(e+1)*(n+1),o=new Float32Array(a*3),c=new Float32Array(a*2),l=[];for(let h=0;h<=n;h++)for(let p=0;p<=e;p++){let u=h*(e+1)+p;o.set(s(p/e,h/n),u*3),c[u*2]=p/e*4,c[u*2+1]=h/n*2,p<e&&h<n&&l.push(u,u+e+1,u+1,u+1,u+e+1,u+e+2)}this.g=pr(new Float32Array(a*3),new Float32Array(a*3),o,c,l),this.malha=new jt(this.g,t),this.malha.frustumCulled=!1,this.malha.castShadow=this.malha.receiveShadow=!0}forma(t){let e=this.g.attributes.position.array,n=this.g.attributes.normal.array,{nu:s,nv:r,fecha:a}=this;for(let c=0;c<=r;c++)for(let l=0;l<=s;l++){let h=t(l/s,c/r);e.set(h,(c*(s+1)+l)*3)}let o=(c,l)=>{a?c=(c+s)%s:c=Ht(c,0,s),l=Ht(l,0,r);let h=(l*(s+1)+c)*3;return[e[h],e[h+1],e[h+2]]};for(let c=0;c<=r;c++)for(let l=0;l<=s;l++){let h=gt.n(gt.x(gt.s(o(l,c+1),o(l,c-1)),gt.s(o(l+1,c),o(l-1,c))));n.set(h,(c*(s+1)+l)*3)}this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=!0}};var mr=-61;function og(i){let{mand:t=97,nar:e=1,quei:n=1,boch:s=1,velho:r=0}=i;return(a,o,c)=>{let l=Math.abs(a),h=ve(a,o,c,0,24,-8,117,120,112);h=ee(h,ve(a,o,c,0,-46,5,t,86,91),50),h=ee(h,jn(l,o,c,57,-34-r*8,55,40*s),36),h=ee(h,ve(a,o,c,0,-101,54,38*n,31*n,32*n),36),h=En(h,jn(l,o,c,48,9,128,31),26),h=ee(h,Ie(a,o,c,0,16,99,0,-14,116,8,11.5),18),h=ee(h,ve(a,o,c,0,-23,119,17*e,14.5,16),11),h=ee(h,jn(l,o,c,17.5*e,-27,108,11.5),9);let p=ve(l,o,c,120,-6,-10,15,33,23);if(p=En(p,ve(l,o,c,134,-4,0,12,20,13),8),h=ee(h,p,10),r){h+=2.2*Math.exp(-Math.pow((o-84-3*Math.cos(a/22))/4.5,2))*Nt(70,40,l)*(c>0)+2*Math.exp(-Math.pow((o-68-3*Math.cos(a/20))/4,2))*Nt(62,34,l)*(c>0);let u=Math.abs((l-30)*.86+(o+38)*.5);h+=3*Math.exp(-u*u/18)*Nt(-74,-58,o)*Nt(-14,-30,o)*(c>0)}return h+1.1*Pe(a/31+7,o/31,c/31)}}var gr=[[0,76],[35,72],[56,58],[70,24],[82,2],[92,30],[118,26],[140,-40],[180,-66]],cg=[[0,-40],[24,-41],[42,-60],[62,-46],[80,-6],[96,4],[110,-60],[180,-150]],Xi=(i,t,e)=>{let n=Math.atan2(Math.abs(t),e)*180/le,s=1;for(;s<i.length-1&&n>i[s][0];)s++;let r=Nt(0,1,(n-i[s-1][0])/(i[s][0]-i[s-1][0]));return Ft(i[s-1][1],i[s][1],r)},lg=[-190,-160,-214,190,260,180],Eo={curto:(i,t)=>[(e,n,s)=>de(i(e,n,s)-9-3.4*(1.1-1.8*ws(e/15,n/15,s/15)),(Xi(gr,e,s)-n)*.8,8),4.6,t],careca:(i,t)=>[(e,n,s)=>de(de(i(e,n,s)-7-3*(1.1-1.8*ws(e/14,n/14,s/14)),(Xi(gr,e,s)-n)*.8,8),n-46+20*Nt(0,-90,s),14),4.6,t],black:(i,t)=>[(e,n,s)=>ve(e,n,s,0,64,-50,168,146,136)-9*(1.15-1.9*ws(e/27,n/27,s/27)),6,t],coque:(i,t)=>[(e,n,s)=>{let r=Math.atan2(e,s+48+(n-60)*.2),a=de(i(e,n,s)-9-2.2*Math.sin(r*26)*Nt(150,60,n),(Xi(gr,e,s)-n)*.8,8),o=e,c=n-164,l=s+40,h=Math.atan2(o,l),p=Math.sqrt(o*o+l*l);return ee(a,ve(e,n,s,0,164,-40,54,40,52)-2.6*Math.sin(h+p*.36),10)},4.6,t],longo:(i,t)=>[(e,n,s)=>{let r=Math.atan2(e,s+30),a=2.2*Math.sin(r*30),o=de(i(e,n,s)-12-a,(Xi(gr,e,s)-n)*.8,8),c=ve(e,n,s,0,-40,-52,136,150,78)-a;return ee(o,de(de(c,s-16-26*Nt(60,-60,n),10),-n-176,16),16)},5.5,t],trancas:(i,t)=>[(e,n,s)=>{let r=Math.atan2(e,s+20),o=de(i(e,n,s)-9-3*Math.cos(r*22),(Xi(gr,e,s)-n)*.8,7);for(let c=0;c<7;c++){let l=(105+c*25)*le/180,h=Math.sin(l)*112,p=Math.cos(l)*100-14,u=(n+400)%26-13;o=ee(o,Ie(e,n,s,h,40,p,h*1.05,-190,p*1.02,13+1.5*Math.cos(u/26*ie)),5)}return o},5.5,t],pano:(i,t)=>[(e,n,s)=>{let r=de(i(e,n,s)-12,(Xi([[0,64],[60,52],[95,24],[180,-40]],e,s)-n)*.9,8),a=[[52,0,.1,127,121,25],[78,4,-.13,122,117,26],[106,6,.12,106,104,26],[131,4,-.1,80,80,26]];for(let[h,p,u,m,g,x]of a){let d=n-h-u*e-.16*(s+10),f=e/m,M=(s+10-p)/g,A=Math.sqrt(f*f+M*M)||1e-6,v=(A-1)*Math.min(m,g);r=ee(r,Math.sqrt(v*v*.9+d*d)-x,7)}r=ee(r,ve(e,n,s,0,150,-4,58,30,56),12);let o=e-26,c=n-116,l=s-104;return ee(r,Math.sqrt(o*o*.8+c*c*1.3+l*l)-27-2*Math.sin(Math.atan2(c,o)*3+Math.hypot(o,c)*.3),8)},5.5,t]},nl=(i,t,e,n,s,r,a)=>{let o=Math.sqrt(i*i/(n*n)+e*e/(s*s)),c=(o-1)*Math.min(n,s),l=Math.abs(t-a)-r;return Math.min(Math.max(c,l),0)+Math.sqrt(Math.max(c,0)**2+Math.max(l,0)**2)-3.5},il=(i,t,e,n,s,r,a,o,c)=>{let l=(t-r)/(a-r),h=c(Ht(l)),p=(Math.sqrt(i*i/(n*n*h*h)+e*e/(s*s*h*h))-1)*Math.min(n,s)*h+o,u=Math.max(t-a+o,r-t+o);return Math.min(Math.max(p,u),0)+Math.sqrt(Math.max(p,0)**2+Math.max(u,0)**2)-o},sl={panama:{b:[-215,30,-205,215,225,205],h:5.2,tira:[92,119],a:124,c:122,y0:66,y1:184,af:i=>1.03-.13*i,f:(i,t,e)=>{let n=80+11*(i/190)**2-13*(e/176)**2,s=il(i,t,e,124,122,66,184,20,r=>1.03-.13*r);return s=En(s,Ie(i,t,e,0,204,-70,0,196,66,20),34),s=En(s,jn(Math.abs(i),t,e,74,174,96,26),40),ee(s,nl(i,t,e,190,176,2.5,n),9)+.8*Pe(i/24,t/24,e/24)}},cartola:{b:[-205,30,-195,205,300,195],h:5.2,tira:[94,136],a:118,c:116,y0:64,y1:266,af:i=>1-.1*Math.sin(i*le)+.05*i,f:(i,t,e)=>{let n=82+20*(i/176)**2*Nt(60,176,Math.abs(i))-9*(e/166)**2,s=il(i,t,e,118,116,64,266,9,r=>1-.1*Math.sin(r*le)+.05*r);return ee(s,nl(i,t,e,176,166,3,n),8)+1.1*Pe(i/26,t/26,e/26)}},palha:{b:[-240,24,-230,240,205,230],h:5.2,tira:[88,106],a:122,c:120,y0:64,y1:170,af:i=>1.02-.1*i,f:(i,t,e)=>{let n=Math.sqrt(i*i+e*e),s=78-14*Nt(130,215,n)+6*Math.sin(Math.atan2(e,i)*3),r=il(i,t,e,122,120,64,170,46,a=>1.02-.1*a);return ee(r,nl(i,t,e,214,204,2.5,s),9)-1.5*Math.sin(n/3.6)*Math.sin(Math.atan2(e,i)*46)}}};function du(i,t){let e=new re,n=og(i),s=dt(i.pele),r=dt("#b3402c"),a=ae(s,dt("#1c0a06"),.5),o=dt(i.corC||"#1d1512"),c=i.mulher?1:0,l=i.fino||4.4,h=(V,Q,k=e)=>{let q=new jt(V,Q);return q.castShadow=q.receiveShadow=!0,k.add(q),q},u=me(n,[-150,-156,-140,150,160,152],l,{pinta:(V,Q,k)=>{let q=Math.abs(V),et=Math.exp(-(((q-62)/30)**2+((Q+36)/24)**2))*(k>0)*(c?.3:.17),st=Math.exp(-((V/20)**2+((Q+24)/16)**2))*(k>90)*.16,nt=q>112?.12:0,ut=ae(s,r,et+st+nt);return i.barbaFeita&&(ut=ae(ut,dt("#2a1a18"),.16*Nt(-30,-62,Q)*(k>0)*Nt(110,80,q))),ut}}),m=h(u,t.pele),g=u.attributes.position.array.slice(),x=new Float32Array(g.length/3);for(let V=0;V<x.length;V++)x[V]=Nt(mr+2,mr-34,g[V*3+1])*Nt(-30,40,g[V*3+2]);let d=45,f=54,M=new Float32Array(d*f);for(let V=0;V<f;V++)for(let Q=0;Q<d;Q++){let k=150,q=-110+Q*5,et=-140+V*5;for(let st=0;st<40&&k>-20;st++){let nt=n(q,et,k);if(nt<.4)break;k-=Math.max(nt*.8,.5)}M[V*d+Q]=k}let A=(V,Q)=>{let k=Ht((V+110)/5,0,d-1.001),q=Ht((Q+140)/5,0,f-1.001),et=k|0,st=q|0,nt=k-et,ut=q-st;return Ft(Ft(M[st*d+et],M[st*d+et+1],nt),Ft(M[(st+1)*d+et],M[(st+1)*d+et+1],nt),ut)},v=i.olhoR||34,I=47,S=8,_=A(I,S)-v+13.5,E=[-1,1].map(V=>{let Q=new re;Q.position.set(V*I,S,_),e.add(Q);let k=new rn(v,28,20),q=(ot,Mt)=>{let Rt=ot.attributes.position.count,pt=new Float32Array(Rt*3);for(let wt=0;wt<Rt;wt++)pt.set(typeof Mt=="function"?Mt(ot.attributes.position.getZ(wt)):Mt,wt*3);return ot.setAttribute("color",new Ye(pt,3)),ot};h(q(k,dt("#fbf5ea")),t.olho,Q).castShadow=!1;let et=new re;Q.add(et);let st=(ot,Mt,Rt,pt=26)=>{let wt=new rn(ot,pt,8,0,ie,0,Mt);wt.rotateX(le/2);let Ot=h(q(wt,Rt),t.olho,et);return Ot.castShadow=!1,Ot},nt=dt(i.iris||"#4a2614");st(v+.5,.5,ae(nt,[0,0,0],.55)),st(v+.8,.43,ot=>ae(ae(nt,dt("#8a5226"),.35),nt,Nt(v*.9,v*.99,ot))),st(v+1.1,.235,[.03,.015,.012]);let ut=(ot,Mt,Rt)=>{let pt=q(new rn(Rt,10,8),[1,1,1]),wt=new jt(pt,t.luzinha),Ot=gt.e(gt.n([ot,Mt,1]),v+.8);wt.position.set(...Ot),wt.scale.z=.2,wt.lookAt(wt.position.clone().multiplyScalar(2)),Q.add(wt)};ut(-.24,.3,5.4),ut(.2,-.24,2.4);let _t=ot=>{let Mt=new re;Q.add(Mt);let Rt=new rn(v+2.2,30,12,0,ie,0,le/2);h(q(Rt,ae(s,ot?dt("#5a2418"):r,ot?.16:.06)),t.pele2,Mt);let pt=new _s(v+2,ot?c?2.7:2.1:1.3,8,40,le);if(pt.rotateX(le/2),h(q(pt,ot?ae(dt("#1a0c08"),s,c?.02:.18):ae(s,dt("#5a2418"),.35)),t.pele,Mt),ot&&c){let wt=new Ue(t.pele,{nu:6,nv:6,raio:Ot=>2.9*(1-Ot*.8),pinta:()=>dt("#140a07")});wt.segue(qe([[V*(v*.93),0,8],[V*(v+6),2,5],[V*(v+13),8,0]],3)),Mt.add(wt.malha)}return Mt};return{o:Q,ir:et,cima:_t(1),baixo:_t(0),s:V}}),H=i.velho?dt(i.corSob||"#e4ddd2"):ae(o,dt("#1a0e0a"),.35),O=[-1,1].map(V=>{let Q=new Ue(t.fosco,{nu:12,nv:8,raio:k=>(c?5:6.6)*(.55+.45*Math.sin(le*Ht(.12+k*.88)))*(1-.35*k),pinta:()=>H});return e.add(Q.malha),{t:Q,s:V}}),U=ae(s,dt(i.batom||"#8c2f2b"),i.batom?.72:c?.46:.3),R=c?6.2:4.8,T=new xn(t.dentro,22,6,()=>dt("#3b0f10")),w=new xn(t.olho,20,2,()=>dt("#fffaf0")),C=new xn(t.dentro,14,3,()=>dt("#c2564e")),D=new Ue(t.labio,{nu:20,nv:8,raio:V=>R*(.35+.65*Math.pow(Math.sin(le*Ht(V,.02,.98)),.6)),pinta:()=>U}),F=new Ue(t.labio,{nu:20,nv:8,raio:V=>R*1.14*(.3+.7*Math.pow(Math.sin(le*Ht(V,.02,.98)),.7)),pinta:()=>ae(U,dt("#d98478"),.1)});[T,w,C].forEach(V=>{V.malha.castShadow=!1,e.add(V.malha)}),e.add(D.malha,F.malha);let G=null;if(i.barba==="bigode"||i.barba==="cavanhaque"||i.barba==="cheia"){let V=i.barba==="bigode"?1:i.barba==="cheia"?1.9:.85;G=[-1,1].map(Q=>{let k=new Ue(t.fosco,{nu:12,nv:8,raio:q=>V*7.4*Math.pow(1-q,.55)*(.72+.5*Math.sin(le*q))+1.1,pinta:()=>i.barba==="cheia"?ae(o,[1,1,1],.12):o});return e.add(k.malha),{t:k,s:Q}})}if(i.barba==="cavanhaque"){let V=me((Q,k,q)=>de(n(Q,k,q)-8-2*(1-1.8*ws(Q/9,k/9,q/9)),ve(Q,k,q,0,-114,74,27,33,60),8),[-50,-164,10,50,-70,130],3.6,{pinta:()=>o});h(V,t.cabelo)}if(i.barba==="cheia"){let V=me((Q,k,q)=>{let et=5*(1.1-1.9*ws(Q/15,k/15,q/15)),st=de(n(Q,k,q)-10-et,(k-Xi(cg,Q,q))*.8,8);return st=ee(st,de(ve(Q,k,q,0,-124,38,74,58,56)-et,k+92,10),18),En(st,ve(Q,k,q,0,-63,108,33,13,40),7)},[-150,-205,-60,150,20,150],4.8,{pinta:()=>o});h(V,t.cabelo)}if(i.cabelo&&Eo[i.cabelo]){let[V,Q,k]=Eo[i.cabelo](n,i.cabelo==="pano"?dt(i.corP||"#fbf6ea"):o),q=V;i.chapeu&&(q=(et,st,nt)=>de(V(et,st,nt),st-96,12)),h(me(q,lg,Q,{pinta:()=>k,ao:12}),i.cabelo==="pano"?t.pano:t.cabelo)}let N=null;if(i.chapeu){let V=sl[i.chapeu],[Q,k]=V.tira,q=dt({panama:"#fbf5e6",cartola:"#1c1717",palha:"#dcb45c"}[i.chapeu]),et=dt(i.fita||{panama:"#c01d1a",cartola:"#c01d1a",palha:"#8a5a2c"}[i.chapeu]);N=new re,h(me(V.f,V.b,V.h,{pinta:()=>q,ao:14}),i.chapeu==="cartola"?t.feltro:t.pano,N);{let st=new xn(t.pano,72,6,()=>et,!0);st.forma((ut,_t)=>{let ot=-ut*ie,Mt=Ft(Q,k,_t),Rt=V.af(Ht((Mt-V.y0)/(V.y1-V.y0)))*1,pt=_t<.01||_t>.99?.6:4.4;return[Math.sin(ot)*(V.a*Rt+pt),Mt,Math.cos(ot)*(V.c*Rt+pt)]}),N.add(st.malha);let nt=me((ut,_t,ot)=>ve(ut,_t,ot,V.a*V.af(.25)+4,(Q+k)/2,0,8,(k-Q)*.52,19)-1.2*Math.sin(ot*.5),[V.a*.8,Q-14,-30,V.a+26,k+14,30],3.6,{pinta:()=>ae(et,[0,0,0],.12)});h(nt,t.pano,N)}N.rotation.x=-.07,e.add(N)}if(i.brinco&&[-1,1].forEach(V=>{let Q=new rn(8.5,14,10),k=new jt(Q,t.ouro);k.position.set(V*124,-46,-2),k.castShadow=!0,e.add(k)}),i.rosa){let V=dt(i.rosa),Q=ae(V,[0,0,0],.5),k=new re,q=(st,nt)=>Math.sin(Math.hypot(st,nt)*.44-Math.atan2(nt,st)),et=me((st,nt,ut)=>{let _t=Math.atan2(nt,st),ot=Math.hypot(st,nt),Mt=36+3.2*Math.cos(_t*5+.4);return ve(st,nt,ut,0,0,0,Mt,Mt,21)-2.6*q(st,nt)*Nt(2,12,ot)},[-46,-46,-26,46,46,30],2.7,{pinta:(st,nt)=>ae(Q,V,Nt(-.9,.35,q(st,nt))),ao:10});h(et,t.pano,k),[[-34,-22,.7],[30,-30,-.7]].forEach(([st,nt,ut])=>{let _t=h(me((ot,Mt,Rt)=>ve(ot,Mt,Rt,0,0,0,26,12,5)-1.2*Math.sin(ot*.5),[-30,-16,-9,30,16,9],3,{pinta:()=>dt("#3f7a3c")}),t.pano,k);_t.position.set(st,nt,-8),_t.rotation.z=ut}),k.position.set(97,74,50),k.rotation.set(-.3,.8,.1),e.add(k)}if(i.ade){let V=dt(i.ade),Q=ae(V,[0,0,0],.45),k=i.cabelo&&Eo[i.cabelo]?Eo[i.cabelo](n,o)[0]:n,q=(pt,wt,Ot)=>Math.min(n(pt,wt,Ot),k(pt,wt,Ot)),et=(pt,wt)=>{let Ot=Math.sin(pt),se=Math.cos(pt),Wt=270;for(;Wt>70&&q(Ot*Wt,wt,se*Wt)>0;)Wt-=4;return Wt+5},st=1.18,nt=64,ut=9,_t=[];for(let pt=0;pt<=nt;pt++)_t.push(et((pt/nt*2-1)*st,74));let ot=pt=>{let wt=Ht(pt)*nt,Ot=Math.min(nt-1,wt|0);return Ft(_t[Ot],_t[Ot+1],wt-Ot)},Mt=pt=>{let wt=Math.abs((pt*7+0)%1-.5)*2;return(34+58*Math.sin(le*pt))*Math.pow(1-wt,.85)},Rt=new xn(t.pano2,nt,ut,(pt,wt)=>wt<.34?ae(V,Q,.25+.35*Math.abs(Math.sin(pt*le*28))):V);Rt.forma((pt,wt)=>{let Ot=(pt*2-1)*st,se=wt<.34?Ft(60,96,wt/.34):96+Mt(pt)*(wt-.34)/.66,Wt=ot(pt)+3+(wt-.34>0?10*(wt-.34):0);return[Math.sin(Ot)*Wt,se,Math.cos(Ot)*Wt]}),e.add(Rt.malha),[62,95].forEach(pt=>{let wt=new Ue(t.metal,{nu:48,nv:7,raio:()=>5.2,pinta:()=>V}),Ot=[];for(let se=0;se<=24;se++){let Wt=(se/12-1)*st;Ot.push([Math.sin(Wt)*(ot(se/24)+5),pt,Math.cos(Wt)*(ot(se/24)+5)])}wt.segue(qe(Ot,8),[0,1,0]),e.add(wt.malha)});for(let pt=0;pt<13;pt++){let wt=(pt/6-1)*.7,Ot=Math.sin(wt)*(ot(.5+wt/st/2)+4),se=[],Wt=9,be=-52-26*Math.cos(wt*1.6);for(let ge=0;ge<=Wt;ge++){let Te=Ft(58,be,ge/Wt),Yt=Ot*(1-.1*ge/Wt);se.push([Yt,Te,Math.max(A(Ht(Yt,-112,112),Te)+13,Math.cos(wt)*ot(.5+wt/st/2)-16*ge/Wt)])}let Me=new Ue(t.metal,{nu:84,nv:6,raio:ge=>1.6+3.6*Math.abs(Math.sin(ge*le*13)),pinta:ge=>ae(V,dt("#fff6dc"),.35)});Me.segue(qe(se,6),[0,0,1]),e.add(Me.malha)}}if(i.oculos){let V=t.armacao;[-1,1].forEach(k=>{let q=new jt(new _s(38,3,8,36),V);q.position.set(k*49,4,_+v+9),q.rotation.y=k*.16,q.castShadow=!0,e.add(q);let et=new Ue(V,{nu:6,nv:6,raio:()=>2.8,pinta:()=>[1,1,1]});et.segue(qe([[k*86,8,_+v+2],[k*112,8,40],[k*122,10,-10]],6)),e.add(et.malha)});let Q=new Ue(V,{nu:6,nv:6,raio:()=>2.8,pinta:()=>[1,1,1]});Q.segue(qe([[-13,8,_+v+12],[0,13,_+v+14],[13,8,_+v+12]],4)),e.add(Q.malha)}let z=-1,X=({olhar:V=[0,0],olho:Q=[1,1],pal:k=0,sob:q=[0,0,0],boca:et=[1.08,.34,0,0,0]})=>{E.forEach(({ir:Yt,cima:L,baixo:Tt},Dt)=>{Yt.rotation.set(-V[1]*.36,V[0]*.5,0);let xt=Q[Dt]*(i.olhoAberto||1),ct=Ht(xt),ue=Ft(-.5,.4,ct)+Math.max(0,xt-1)*.75+V[1]*.12*ct-k*.12*ct,Bt=Ft(-.5,-.62,ct)-Math.max(0,xt-1)*.35+k*.46*ct;L.rotation.x=-ue,Tt.rotation.x=le-Bt}),O.forEach(({t:Yt,s:L})=>{let[Tt,Dt,xt]=q,ct=(ue,Bt)=>[L*ue,Bt,A(L*ue,Bt)+5.2];Yt.segue(qe([ct(20,50+Tt*11+Dt*10),ct(47,58.5+Tt*12+Dt*2+xt*5),ct(77,48+Tt*9-Dt*7)],10),[0,0,1])});let[st,nt,ut,_t,ot]=et,Mt=33*st*(1-.5*_t),Rt=mr+12*nt*(1-.3*ut),pt=mr-6*nt+ut*5,wt=pt-ut*(36+10*_t)*(1-.1*ot),Ot=2+1.2*ut,se=Yt=>Ft(Rt,pt,1-Math.abs(Yt)**2.2),Wt=Yt=>Ft(Rt,wt,1-Math.abs(Yt)**Ot),be=Yt=>Mt*Yt*(1+.1*_t*(1-Yt*Yt)),Me=(Yt,L,Tt)=>A(Yt,L)+Tt;T.forma((Yt,L)=>{let Tt=Yt*2-1,Dt=be(Tt),xt=Ft(se(Tt)+1.5,Wt(Tt)-1.5,L);return[Dt,xt,Me(Dt,xt,1.2)]}),w.malha.visible=ot>.02&&ut>.04,w.malha.visible&&w.forma((Yt,L)=>{let Tt=(Yt*2-1)*.9,Dt=be(Tt),xt=se(Tt)-Wt(Tt),ct=se(Tt)+1-L*Math.min(15,xt*.62+1)*ot;return[Dt,ct,Me(Dt,ct,2.6)]}),C.malha.visible=ut>.22,C.malha.visible&&C.forma((Yt,L)=>{let Tt=(Yt*2-1)*.62,Dt=be(Tt),xt=Wt(Tt)+1+L*(1-Tt*Tt*1.6)*ut*15;return[Dt,xt,Me(Dt,xt,2)]});let ge=(Yt,L,Tt)=>{let Dt=[];for(let xt=0;xt<=12;xt++){let ct=xt/6-1,ue=be(ct),Bt=Yt(ct)+L*(1-ct*ct);Dt.push([ue,Bt,Me(ue,Bt,Tt)])}return qe(Dt,3)};D.segue(ge(se,R*.62,1.6),[0,0,1]),F.segue(ge(Wt,-R*.72,1.9),[0,0,1]),G&&G.forEach(({t:Yt,s:L})=>{let Tt=(ct,ue,Bt=5)=>[L*ct,ue,A(L*ct,ue)+Bt],Dt=Rt-mr,xt=i.barba==="bigode";Yt.segue(qe(xt?[Tt(1,-45+ut*2),Tt(18,-49+ut*2+Dt*.2),Tt(34+3*nt,-50+Dt*.6),Tt(43+4*nt,-42+Dt*.7,4)]:[Tt(1,-43+ut*2),Tt(20,-48+ut*2+Dt*.2),Tt((i.barba==="cheia"?42:36)+3*nt,-60+Dt*.6),Tt((i.barba==="cheia"?54:41)+3*nt,-80+Dt*.4,4)],7),[0,0,1])});let Te=Math.round(ut*40)/40;if(Te!==z){z=Te;let Yt=u.attributes.position.array;for(let L=0;L<x.length;L++)Yt[L*3+1]=g[L*3+1]-x[L]*Te*11;u.attributes.position.needsUpdate=!0}};return X({}),{G:e,rosto:X,ch:N,zF:A}}var Yi={solta:[.26,.32,.38,.44,.1,.35,.3,.8],aberta:[.02,.03,.05,.08,.55,.95,.02,.6],reta:[.03,.03,.03,.04,.02,.18,.12,.6],punho:[.96,1,1,1,0,.1,.95,1],aponta:[.02,.95,1,1,0,.15,.9,1],segura:[.66,.68,.7,.72,.05,.45,.62,1],pinca:[.58,.62,.8,.9,.04,.45,.6,.9],concha:[.22,.22,.24,.28,.06,.45,.22,1],paz:[.02,.02,.98,1,.6,.1,.9,1],tres:[.02,.02,.04,1,.55,.1,.92,1],apoia:[.14,.16,.18,.22,.3,.7,.1,.9],abraca:[.2,.22,.25,.3,.25,.6,.15,.9]},pu=[[20,50,42,10.4],[7,54,47,10.6],[-6.5,52,43,10.2],[-19,46,34,9.2]],Co=class{constructor(t,e,n){this.G=new re,this.k=-n;let s=-n,r=dt(e),a=ae(r,dt("#e8a884"),.22),o=ae(r,dt("#f3c6ae"),.45),c=(g,x,d)=>ae(r,a,Ht(d/9)),l=(g,x,d)=>{let f=g*s,M=ve(f,x,d,-1,29,0,28.5,31,14.5);return M=ee(M,ve(f,x,d,-1,45,-1,26,16,12.5),12),M=ee(M,Ie(f,x,d,8,12,3,27,30,5,13,10.5),12),M=ee(M,ve(f,x,d,-15,20,5,12,20,10),9),ee(M,Ie(f,x,d,0,-16,0,0,8,0,17,17),12)},h=new jt(me(l,[-44,-36,-24,44,68,26],3.4,{pinta:c,ao:9,uvR:60}),t.pele);h.castShadow=h.receiveShadow=!0,this.G.add(h);let p=(g,x)=>{let d=new Ue(t.pele,{nu:x,nv:9,raio:f=>g*(1.03-.1*f+.05*Math.cos(f*le*4)*(1-f)),pinta:()=>r});return this.G.add(d.malha),d};this.d=pu.map(([,,,g])=>p(g,11)),this.p=p(11.6,9);let u=new rn(1,10,8),m=new Float32Array(u.attributes.position.count*3);for(let g=0;g<m.length;g+=3)m.set(o,g);u.setAttribute("color",new Ye(m,3)),this.u=[0,1,2,3,4].map(g=>{let x=new jt(u,t.pele2);return this.G.add(x),x}),this.forma(Yi.solta)}forma(t){let e=this.k,n=t[4];pu.forEach(([f,M,A,v],I)=>{let S=Ht(t[I],-.12,1.05),_=(f-1)/22*n*.42,E=S*1.42,H=E+S*1.62*t[7],O=H+S*1*t[7],U=A*.42,R=A*.33,T=A*.27,w=[[f*.92,M-16,0],[f,M,-1]],C=(D,F)=>{let G=w[w.length-1],N=Math.cos(D)*F;w.push([G[0]+Math.sin(_)*N-f*.02*Math.sin(D)*F*.5,G[1]+Math.cos(_)*N,G[2]+Math.sin(D)*F])};C(E,U),C(H,R),C(O,T),this.d[I].segue(qe(w.map(D=>[D[0]*e,D[1],D[2]]),6),[0,-Math.sin(H),Math.cos(H)]),this.unha(I,w[w.length-1],O,_,v)});let s=t[5],r=t[6],a=[19,15,5],o=Ft(.45,1,s)*(1-r*.75),c=Ft(.12,.3,s)+r*.85,l=Ft(.95,.42,s),h=Math.hypot(o,l,c),p=[o/h,l/h,c/h],u=[a[0]+p[0]*24,a[1]+p[1]*24,a[2]+p[2]*22],m=[p[0]-r*1.7,p[1]+.05-r*.12,p[2]+r*.25],g=Math.hypot(...m),x=[u[0]+m[0]/g*25,u[1]+m[1]/g*25,u[2]+m[2]/g*25];this.p.segue(qe([[10,2,2],a,u,x].map(f=>[f[0]*e,f[1],f[2]]),6),[0,.2,1]);let d=this.u[4];d.position.set((x[0]+m[0]/g*6)*e,x[1]+m[1]/g*6,x[2]+m[2]/g*6-7),d.scale.set(6.4,7.6,3.6),d.rotation.set(0,0,-Math.atan2(m[0]*e,m[1]))}unha(t,e,n,s,r){let a=this.u[t],o=this.k,c=Math.sin(n),l=-Math.cos(n);a.position.set((e[0]+Math.sin(s)*2)*o,e[1]+Math.cos(n)*3+c*r*.66,e[2]+Math.sin(n)*3+l*r*.66),a.scale.set(r*.6,r*.74,r*.42),a.rotation.set(n,0,-s*o)}};var vn=i=>new J(...i),Ro=(i,t,e)=>new Be().setFromEuler(new cn(i,t,e,"YXZ")),Ci=i=>[i.x,i.y,i.z],mu=(i,t)=>{if(t<=i[0][0])return i[0][1];for(let e=1;e<i.length;e++)if(t<=i[e][0]){let[n,s]=i[e-1],[r,a]=i[e],o=i[e-2]||i[e-1],c=i[e+1]||i[e],l=(t-n)/(r-n),h=(a-o[1])/(r-o[0]||1)*(r-n),p=(c[1]-s)/(c[0]-n||1)*(r-n),u=l*l,m=u*l;return(2*m-3*u+1)*s+(m-2*u+l)*h+(-2*m+3*u)*a+(m-u)*p}return i[i.length-1][1]},Zi={q:290,cint:365,peito:480,omb:535,pesc:588,cab:735};function hg(i){let t=i.mulher,e=i.larg||1,n=i.barriga||0,s=t?[[215,92],[275,97],[325,85],[368,75],[430,80],[485,86],[530,84],[566,54],[600,38]]:[[215,86],[275,90],[325,87],[370,87],[430,91],[485,97],[530,94],[566,60],[600,40]],r=t?[[215,70],[275,75],[325,66],[368,60],[430,64],[485,66],[530,56],[566,42],[600,36]]:[[215,64],[275,68],[325,66],[370,66],[430,68],[485,70],[530,60],[566,46],[600,38]];return(a,o,c)=>{let l=mu(s,o)*e,h=mu(r,o)*(e*.5+.5),p=a/l,u=(c+4*Nt(420,560,o))/h,m=(Math.pow(Math.pow(Math.abs(p),2.25)+Math.pow(Math.abs(u),2.25),1/2.25)-1)*Math.min(l,h);return m=ee(m,jn(Math.abs(a),o,c,86*e,528,-5,34),26),t&&(m=ee(m,ve(Math.abs(a),o,c,33*e,466,36*e,35,35,34),24)),n&&(m=ee(m,ve(a,o,c,0,378,20,84*e+n*8,74+n*10,64+n*16),40)),m}}var As=class{constructor(t){this.m=t;let e=t.geometry;this.P=e.attributes.position.array.slice(),this.N=e.attributes.normal.array.slice(),t.frustumCulled=!1}move(t){let e=this.P,n=this.N,s=this.m.geometry.attributes.position.array,r=this.m.geometry.attributes.normal.array,{K:a,y0:o,h:c,n:l}=t;for(let h=0;h<e.length;h+=3){let p=e[h],u=e[h+1],m=e[h+2],g=Ht((u-o)/c,0,l-1.001),x=g|0,d=g-x,f=a[x],M=a[x+1],A=u-(o+g*c),v=F=>f[F]+(M[F]-f[F])*d,I=v(3),S=v(4),_=v(5),E=v(6),H=v(7),O=v(8),U=v(9),R=v(10),T=v(11);s[h]=v(0)+p*I+A*E+m*U,s[h+1]=v(1)+p*S+A*H+m*R,s[h+2]=v(2)+p*_+A*O+m*T;let w=n[h],C=n[h+1],D=n[h+2];r[h]=w*I+C*E+D*U,r[h+1]=w*S+C*H+D*R,r[h+2]=w*_+C*O+D*T}this.m.geometry.attributes.position.needsUpdate=this.m.geometry.attributes.normal.needsUpdate=!0}},Io=class{constructor(t,e){this.d=t,this.M=e;let n=this.G=new re,s=this.dob=[],r=dt(t.pele),a=t.larg||1,o=!!t.mulher,c=(R,T)=>{let w=new jt(R,T);return w.castShadow=w.receiveShadow=!0,n.add(w),w},l=(R,T,w,C,D=e.pano,F={})=>{let G=c(me(R,T,w,{pinta:typeof C=="function"?C:()=>C,ao:16,uvR:90,...F}),D);return s.push(new As(G)),G},h=hg(t),p=(R,T,w,C=1)=>1.5*C*Pe(R/22,T/15+3,w/22),u=[-150,205,-120,150,620,130],m=(R,T,w,C,D=10)=>de(de(R,T-C,D),w-T,D),g=(R,T,w,C,D=5)=>(F,G,N)=>N<-6?40:de(R(F,G,N)-w-C,T(F,G)*.8,D);this.pesc=new Ue(e.pele,{nu:8,nv:16,raio:()=>o?31:36,pinta:()=>ae(r,dt("#2a120a"),.1)}),n.add(this.pesc.malha),l((R,T,w)=>m(h(R,T,w)+1,T,500,598,12),[-125,490,-80,125,612,90],5.4,r,e.pele);let x=dt(t.calca||"#3f5a8a"),d=t.saia;if(this.saia=null,!d)l((R,T,w)=>{let C=m(h(R,T,w)-1.5-p(R,T,w),T,247,t.cintura||352,20);return ee(C,Ie(Math.abs(R),T,w,42*a,272,0,42*a,254,0,38*a,36*a),16)},[-130,196,-100,130,370,110],5.6,x);else{l((T,w,C)=>m(h(T,w,C)-2,w,300,375,12),[-120,285,-100,120,385,100],6,dt(t.corS||t.cor));let R=dt(t.corS||t.cor);if(this.saia=new xn(e.pano2,84,16,()=>R,!0),n.add(this.saia.malha),t.barra){let T=dt(t.barra);this.barra=new xn(e.pano2,t.renda?168:84,4,()=>T,!0),n.add(this.barra.malha)}}let f=dt(t.cor),M=dt(t.cor2||t.cor),A=t.roupa||"camiseta",v=(R,T,w,C,D=5.5)=>R.forEach(F=>{let G=130;for(let X=0;X<60;X++){let V=h(T,F,G)-w;if(V<.3)break;G-=V*.8}let N=new rn(D,12,8);N.scale(1,1,.55),N.translate(T,F,G);let z=new Float32Array(N.attributes.position.count*3);for(let X=0;X<z.length;X+=3)z.set(C,X);N.setAttribute("color",new Ye(z,3)),s.push(new As(c(N,e.pano)))}),I=(R,T=6,w=22)=>l((C,D,F)=>{let G=D-585-F*.16,N=Math.hypot(Math.max(Math.abs(G)-9,0),Math.hypot(C/1.05,F+2)-42)-T;return En(N,Math.max(Math.abs(C)-w*Ht((598-D)/34+.45),-F),6)},[-70,556,-70,70,618,70],4,R);if(this.manga={longa:[0,.9],curta:[0,.4],bufa:[0,.36],media:[0,.58],nada:null}[t.manga||(A==="camiseta"?"curta":"longa")],A==="camiseta"||A==="bata"||A==="camisa"){let R=A==="bata"?t.hem||236:t.dentro?338:262,T=(w,C,D)=>C-(D>0?Ft(578,t.decote||560,Nt(34,0,Math.abs(w))*Nt(0,40,D)):584);l((w,C,D)=>{let F=m(h(w,C,D)-6-(A==="bata"?5*Nt(420,250,C):2.5*Nt(340,270,C))-p(w,C,D,1.3),C,R,620,8);return A!=="camisa"?F=de(F,T(w,C,D)*.8,7):F=de(F,C-586,8),F},u,5.2,f),(A==="camiseta"||A==="bata")&&l((w,C,D)=>{let F=Math.abs(T(w,C,D)*.8+1)-5.4;return de(Math.hypot(Math.max(F,0),Math.max(Math.abs(h(w,C,D)-6)-2.5,0))-2.6,502-C,8)},[-90,520,-90,90,604,100],4,t.golaC?dt(t.golaC):ae(f,[0,0,0],.12)),A==="camisa"&&(I(f),l(g(h,(w,C)=>Math.max(Math.abs(w)-7,C-582,R-C),6.5,2.4,3),[-14,R-4,-4,14,590,130],3.8,ae(f,[0,0,0],.05)),v([560,522,484,446,408,370,332].filter(w=>w>R+16),0,10,dt(t.botao||"#e8dcc4"),4.6),t.bolso!==0&&l(g(h,(w,C)=>Math.max(Math.abs(w-46)-20,Math.abs(C-478)-22-(C<478?-Math.abs(w-46)*.25:0)),6.5,3.2,4),[18,446,0,74,508,110],4,ae(f,[0,0,0],.05))),A==="bata"&&t.renda&&l(g(h,(w,C)=>Math.max(Math.abs(w)-26-3*Math.sin(C*.42),C-566,R+90-C),7,2.6,3),[-40,R+80,-4,40,575,130],3.8,ae(f,[1,1,1],.5))}if(A==="vestido"){let R=t.decote||540,T=(w,C,D)=>C-(D>0?Ft(576,R,Nt(52,0,Math.abs(w))*Nt(0,36,D)):572);l((w,C,D)=>de(m(h(w,C,D)-6-p(w,C,D),C,352,600,10),T(w,C,D)*.8,7),u,5.2,f),l((w,C,D)=>{let F=T(w,C,D)*.8+3,G=Math.atan2(w,D),N=Math.hypot(Math.max(Math.abs(F)-8-2.4*Math.sin(G*22),0),Math.max(Math.abs(h(w,C,D)-8.5)-1.6,0))-2.8;return de(N,492-C,8)},[-120,490,-90,120,604,110],4,t.gola2?dt(t.gola2):ae(f,[1,1,1],.5)),l((w,C,D)=>{let F=h(w,C,D)-7;return Math.hypot(Math.max(F,0),Math.max(Math.abs(C-364-3*Math.sin(w*.04))-10,0))-4.2},[-110,338,-90,110,392,96],4.4,M)}if(A==="terno"||A==="colete"||A==="jaleco"){let R=dt(t.camisaC||"#fffaf0"),T=A==="colete";l((G,N,z)=>m(h(G,N,z)-3,N,400,590,10),[-125,392,-90,125,604,100],5.4,R),I(R,5.4,15);let w=(G,N)=>G>404?Ft(3,37,Nt(404,575,G)):Ft(3,A==="jaleco"?16:22,Nt(404,240,G)),C=dt(t.colete||t.cor);if(!T&&t.colete&&l((G,N,z)=>En(m(h(G,N,z)-6-p(G,N,z,.5),N,318,566,9),Math.max(Math.abs(G)-Ft(0,30,Nt(462,566,N)),466-N,-z),5),[-125,308,-90,125,580,110],5,C),t.colete&&v([446,414,382,350],0,8.5,dt(t.botao||"#c79a3c"),5),t.gravata==="borboleta")l(g(h,(G,N)=>Math.max(Math.abs(N-572)-(4+Math.abs(G)*.42),Math.abs(G)-27),8,7,5),[-36,548,0,36,598,120],3.6,dt(t.gravC||"#17110f"));else if(t.gravata){let G=dt(t.gravata);l(g(h,(N,z)=>Math.max(Math.abs(N)-Ft(9.5,17,Nt(560,440,z)),z-566,(t.colete?420:392)-z+Math.abs(N)*.9),5,5,5),[-28,380,0,28,574,120],3.8,G),l(g(h,(N,z)=>Math.max(Math.abs(N)-Ft(9,14,Nt(558,584,z)),Math.abs(z-570)-13),8,8,6),[-24,546,0,24,594,120],3.6,ae(G,[0,0,0],.1))}let D=t.hem||(A==="jaleco"?150:T?300:238);if(l((G,N,z)=>{let X=T?0:Nt(330,D,N)*(A==="jaleco"?16:11),V=m(h(G,Math.max(N,216),z)-(T?7:11)-X-p(G,N,z,1.4),N,D,600,10);return V=de(V,N-(z>0?590:584),8),En(V,Math.max(Math.abs(G+(T?0:2))-w(N,z),-z-8),7)},[-150,D-14,-125,150,610,135],5.2,f),!T){let G=(z,X)=>{let V=Math.abs(z+2),Q=w(X),k=Ft(2,30,Nt(410,510,X))*Nt(588,556,X)+6,q=Math.max(518-X-(V-Q)*.55,X-530-(V-Q)*.1);return Math.max(V-Q-k,Q-1-V,412-X,X-586,-q-0>0&&V>Q+15?6+Math.min(0,q)*0:-9)},N=t.lapela?dt(t.lapela):ae(f,[0,0,0],.06);l(g(h,G,12.5,4.6,5),[-86,400,-6,86,594,130],3.8,N,(t.lapela,e.pano)),v(t.botoes||[392,356],1,14.5,dt(t.botao||ug(t.cor)),5.6),[-1,1].forEach(z=>l(g(h,(X,V)=>Math.max(Math.abs(X-z*56)-24,Math.abs(V-322+z*(X-z*56)*.1)-6.5),17,3.6,4),[z*56-34,304,-10,z*56+34,342,130],4,ae(f,[0,0,0],.08))),t.lenco&&l(g(h,(z,X)=>{let V=z-52,Q=X-494;return Math.max(Math.abs(V)-13,-Q-3,Q-13+Math.abs((V+13)%13-6.5)*1.3)},13,6,4),[32,484,0,72,520,120],3.4,dt(t.lenco))}t.avental&&(l((G,N,z)=>{let X=h(G,Math.max(N,216),z)-13-Nt(330,170,N)*12;return de(de(de(Math.abs(X)-3.4,Math.abs(G)-84,7),N-352,7),170-N,8)-0*(z>0?0:9)+(z<0?30:0)},[-100,160,0,100,362,130],4.8,dt(t.avental)),l((G,N,z)=>Math.hypot(Math.max(h(G,N,z)-10,0),Math.max(Math.abs(N-350)-7,0))-4,[-120,334,-100,120,368,110],4.6,dt(t.avental)))}if(t.faixa){let R=dt(t.faixa);l((T,w,C)=>Math.hypot(Math.max(h(T,w,C)-(A==="terno"?13:9),0),Math.max(Math.abs(w-346-4*Math.sin(T*.03+1))-15-2*Math.sin(T*.12),0))-4.5,[-130,318,-110,130,376,118],4.6,R),l((T,w,C)=>{let D=h(T,Math.max(w,216),C)-19-Nt(330,190,w)*10;return de(Math.max(Math.abs(D)-4,-C),Math.max(Math.abs(T-58-(330-w)*.06)-14-Nt(330,190,w)*5,190-w,w-346)*.8,5)},[28,180,0,100,352,140],4.4,ae(R,[0,0,0],.08))}t.cinto&&l((R,T,w)=>Math.hypot(Math.max(h(R,T,w)-4,0),Math.max(Math.abs(T-346)-7,0))-3.4,[-115,332,-95,115,360,100],4.6,dt(t.cinto)),(t.guias||[]).forEach((R,T)=>{let w=Array.isArray(R)?R:[R],C=A==="terno"?14:A==="vestido"?8:9,D=470-T*34,F=46+T*8,G=[];for(let nt=0;nt<F;nt++){let ut=(nt+.5)/F*ie,_t=Math.sin(ut)*(58+T*6)*(1-.25*Math.max(0,-Math.cos(ut))),ot=Nt(-.2,.95,Math.cos(ut)),Mt=Ft(586,D,Math.pow(ot,1.25))-Math.abs(Math.sin(ut))**4*-2,Rt=Math.cos(ut)>-.25?120:-120,pt=Math.sign(Rt);for(let wt=0;wt<70;wt++){let Ot=h(_t,Mt,Rt)-C;if(Ot<.4)break;Rt-=pt*Math.max(.4,Ot*.7)}Math.abs(Rt)<2||G.push([_t,Mt,Rt,dt(w[nt%w.length])])}let N=[],z=[],X=[],V=[],Q=[],k=new rn(t.conta||4.6,8,6),q=k.attributes.position.array,et=k.attributes.normal.array,st=k.index.array;G.forEach(([nt,ut,_t,ot])=>{let Mt=N.length/3;for(let Rt=0;Rt<q.length;Rt+=3)N.push(q[Rt]+nt,q[Rt+1]+ut,q[Rt+2]+_t),z.push(et[Rt],et[Rt+1],et[Rt+2]),X.push(...ot),V.push(0,0);for(let Rt of st)Q.push(Rt+Mt)}),s.push(new As(c(pr(N,z,X,V,Q),e.olho)))});let S=o?21:24,_=this.manga,E=dt(t.mangaC||t.cor),H=(o?27:30)*(t.mangaL||1);this.bra=[-1,1].map(R=>{let T={s:R};if(T.pele=new Ue(e.pele,{nu:20,nv:14,raio:w=>Ft(S+3,S-3.5,w)+1.6*Math.sin(w*le)+(w>.93?-1.5:0),pinta:()=>r}),n.add(T.pele.malha),_){let[w,C]=_,D=t.manga==="bufa",F=t.manga==="media"||A==="bata";T.manga=new Ue(e.pano,{nu:_[1]>.6?26:14,nv:18,de:w,ate:C,capa:[1,.28],raio:(G,N)=>{let z=(G-w)/(C-w),X=H+5*(1-z)*(1-z);return D?X+=11*Math.sin(le*Ht(z*1.05))**.7-4*z:F?X+=9*z*z:C>.6?X+=1.3*Math.sin(G*46+2*Math.cos(N))*Nt(.2,.42,G)*Nt(.75,.52,G)*1.4+(z>.965?1.8:0):X+=2.5*z,X+.9*Math.sin(N*3+G*14)},pinta:G=>(G-w)/(C-w)>.93&&t.punhoC?dt(t.punhoC):E}),n.add(T.manga.malha),t.punho&&(T.punho=new Ue(e.pano,{nu:3,nv:16,de:C-.02,ate:C+.045,capa:[0,.25],raio:()=>H-2.5,pinta:()=>dt(t.punho)}),n.add(T.punho.malha))}return T.mao=new Co(e,t.luva||t.pele,R),n.add(T.mao.G),T});let O=!d&&!t.bermuda,U=dt(t.perna||t.pele);if(this.per=[-1,1].map(R=>{let T={s:R},w=(o?35:39)*a;return T.t=new Ue(O?e.pano:e.pele,{nu:24,nv:16,capa:[1,.2],raio:(C,D)=>O?Ft(w+4,32,Nt(0,.7,C))+4*Nt(.75,1,C)+1.4*Math.sin(C*34+2*Math.cos(D+R))*(Nt(.35,.5,C)*Nt(.68,.55,C)+Nt(.82,.95,C)):Ft(w-6,19,Nt(0,.95,C))+3.5*Math.sin(Ht((C-.5)/.4)*le),pinta:()=>O?x:U}),n.add(T.t.malha),t.bermuda&&(T.b=new Ue(e.pano,{nu:12,nv:16,ate:.5,capa:[1,.25],raio:C=>w+4+4*C,pinta:()=>x}),n.add(T.b.malha)),T.pe=this.fazPe(R,e,r),n.add(T.pe),T}),t.capa){let R=dt(t.capa),T=dt(t.forro||"#a5181d"),w=t.capaB?dt(t.capaB):null;this.capa=new xn(e.capaF,44,20,(D,F)=>w&&(F>.955||D<.022||D>.978)?w:R),n.add(this.capa.malha);let C=new xn(e.capaT,44,20,()=>T);this.forro=C,C.g.setAttribute("position",this.capa.g.attributes.position),C.g.setAttribute("normal",this.capa.g.attributes.normal),n.add(C.malha),l((D,F,G)=>{let N=Math.atan2(D,G),z=F-Ft(578,602,Nt(.6,2.6,Math.abs(N)))-2,X=Math.hypot(D*.93,G+6);return Math.max(Math.hypot(Math.max(Math.abs(z)-13*Nt(.42,1.1,Math.abs(N)),0),Math.max(Math.abs(X-55-z*.35)-1,0))-5.5,.45-Math.abs(N)>0?(.45-Math.abs(N))*60:-9)},[-90,545,-90,90,632,80],4.4,dt(t.golaCapa||t.capa),e.feltro),[-1,1].forEach(D=>{let F=new rn(9,14,10);F.translate(D*36,566,50),s.push(new As(c(F,e.ouro)))})}this.cab=du({mand:o?92:97,...t},e),this.cabP=new re,this.cabP.add(this.cab.G),this.cab.G.position.set(0,122,10),this.cabP.scale.setScalar(t.cabE||1),n.add(this.cabP),this.col={K:[],y0:200,h:18,n:25},this.pose({})}fazPe(t,e,n){let s=this.d,r=new re,a=s.pe||"sapato",o=dt(s.sapato||"#4a2a1a"),c=dt(s.sapato2||s.sapato||"#4a2a1a"),l=dt(s.sola||"#20140f"),h=(m,g,x,d,f)=>{let M=new jt(me(m,g,x,{pinta:typeof d=="function"?d:()=>d,ao:12,uvR:50}),f);M.castShadow=M.receiveShadow=!0,r.add(M)},p=[-48,-54,-58,48,40,104],u=(m,g,x,d=0)=>{let f=ve(m,g,x,t*2,-26,48,34+d,23+d,42+d);return f=ee(f,ve(m,g,x,0,-22,-10,28+d,28+d,36+d),22),de(f,-46-g-d,6)};if(a==="descalco"||a==="sandalia")h((m,g,x)=>{let d=ve(m,g,x,t*2,-30,34,29,15,40);d=ee(d,ve(m,g,x,0,-22,-12,22,25,30),20),d=ee(d,Ie(m,g,x,0,-20,-4,0,20,0,20,19),14);for(let f=0;f<5;f++)d=ee(d,jn(m,g,x,t*(-20+f*11.4),-33,73-f*3.4-(f===0?0:2),f===0?10.5:7.6-f*.2),4);return de(d,-46-g,4)},p,4,n,e.pele),a==="sandalia"&&(h((m,g,x)=>de(ve(m,g,x,t*2,-46,26,34,9,60),-54-g,3),p,4.6,l,e.pano),h((m,g,x)=>{let d=ee(ve(m,g,x,t*2,-30,34,29,15,40),ve(m,g,x,0,-22,-12,22,25,30),20);return de(Math.abs(d-2.5)-2.2,Math.min(Math.abs(x-46+Math.abs(m)*.2)-8,Math.hypot(g+6,(x+4)*.6)-9)*.9,3)+(g<-44?20:0)},p,3.8,o,e.pano));else{let m=(g,x,d)=>a==="tenis"?d>58:d>44-6*Math.cos(g*.09)||d<-26;if(h((g,x,d)=>u(g,x,d),p,4,(g,x,d)=>o,a==="tenis"?e.pano:e.sapato),s.sapato2&&(h((g,x,d)=>de(u(g,x,d,2.4),-(d-46+7*Math.cos(g*.1)),3),p,3.8,c,e.sapato),h((g,x,d)=>de(u(g,x,d,2.4),d+20,3),p,4,c,e.sapato)),h((g,x,d)=>{let f=u(g,x,d,3.5);return de(de(f,x+37-(a==="tenis"?-4:0),3),-48.5-x,3)},p,4,a==="tenis"?dt("#fbf7ee"):l,e.pano),a==="tenis")for(let g=0;g<3;g++)h((x,d,f)=>Ie(x,d,f,-13,-2-g*5.5,20+g*13,13,-2-g*5.5,20+g*13,3.4),[-22,-24,8,22,8,60],3,dt("#fbf7ee"),e.pano)}return r}pose({raiz:t=[0,0,0],giro:e=0,qp:n=[0,0,0],qr:s=[0,0,0],tr:r=[0,0,0],omb:a=[0,0],ombf:o=[0,0],cr:c=[0,0,0],m:l=[null,null],p:h=[null,null],rosto:p={},pano:u={},ar:m=0,vento:g=0}){let x=this.d,d=x.larg||1,f=Ro(...s),M=f.clone().multiply(Ro(...r)),A=this.col,v=vn([n[0],Zi.q+n[1],n[2]]),I=A.K,S=new Be,_=new J,E=[],H=[];{let D=v.clone(),F=new J,G=N=>S.slerpQuaternions(f,M,Nt(312,470,N));for(let N=Zi.q;N<=A.y0+A.h*A.n;N+=2)H.push([N,D.x,D.y,D.z]),F.set(0,1,0).applyQuaternion(G(N)),D.addScaledVector(F,2*(1+m*.012*Nt(380,500,N)));for(let N=0;N<A.n;N++){let z=A.y0+N*A.h,X;if(z<=Zi.q)F.set(0,1,0).applyQuaternion(f),X=[v.x+F.x*(z-Zi.q),v.y+F.y*(z-Zi.q),v.z+F.z*(z-Zi.q)];else{let nt=Ht(Math.round((z-Zi.q)/2),0,H.length-1);X=H[nt].slice(1)}G(z);let V=_.set(1,0,0).applyQuaternion(S),Q=[V.x,V.y,V.z],k=_.set(0,1,0).applyQuaternion(S),q=[k.x,k.y,k.z],et=_.set(0,0,1).applyQuaternion(S),st=1+m*.018*Nt(400,480,z)*Nt(580,520,z);I[N]=[...X,Q[0]*st,Q[1]*st,Q[2]*st,...q,et.x*st,et.y*st,et.z*st]}}let O=(D,F,G)=>{let N=Ht((F-A.y0)/A.h,0,A.n-1.001),z=N|0,X=N-z,V=I[z],Q=I[z+1],k=q=>V[q]+(Q[q]-V[q])*X;return[0,1,2].map(q=>k(q)+D*k(3+q)+G*k(9+q))};this.naCol=O,this.dob.forEach(D=>D.move(A));let U=O(0,572,-6),R=O(0,606,0);this.pesc.segue(qe([U,O(0,590,-3),gt.m(R,[0,26,2])],8),[0,0,1]),this.cabP.position.set(...R);let T=Ro(...c);this.cabP.quaternion.copy(T),this.cab.rosto(p),this.centroCab=Ci(vn([0,122,10]).applyQuaternion(T).add(vn(R)));let w=M;this.ombros=[],this.bra.forEach((D,F)=>{let G=D.s,N=O(G*(88*d+2),530+a[F]*24,-5+o[F]*20),z=l[F]||{},X=z.peito||0,V=z.f||Yi.solta,Q=z.p||[G*150,300,40],k=z.d||[G*.12,-1,.12],q=z.n||[-G,0,.1];if(X>0){let L=O(0,480,0),Tt=Dt=>Ci(vn(Dt).applyQuaternion(M));Q=gt.l(Q,gt.m(L,Tt([Q[0],Q[1]-480,Q[2]])),X),k=gt.l(k,Tt(k),X),q=gt.l(q,Tt(q),X)}if(z.cab>.001){let L=Dt=>Ci(vn(Dt).applyQuaternion(T)),Tt=z.p||Q;Q=gt.l(Q,gt.m(R,L([Tt[0],Tt[1]-606,Tt[2]])),z.cab),k=gt.l(k,L(z.d||k),z.cab),q=gt.l(q,L(z.n||q),z.cab)}k=gt.n(k),q=gt.n(gt.s(q,gt.e(k,gt.p(q,k))));let et=gt.s(Q,gt.e(k,30)),st=122,nt=118,ut=gt.s(et,N),_t=gt.c(ut),ot=(st+nt)*1,Mt=N;if(_t>ot){let L=_t-ot;Mt=gt.m(N,gt.e(gt.n(ut),Math.min(L,22)));let Tt=gt.s(et,Mt);gt.c(Tt)>ot*1.06&&(et=gt.m(Mt,gt.e(gt.n(Tt),ot*1.06))),_t=Math.min(gt.c(gt.s(et,Mt)),ot*.999)}_t=Math.max(_t,38);let Rt=gt.n(gt.s(et,Mt)),pt=(z.c===void 0?.35:z.c)*le/2,wt=Ci(vn([G*Math.sin(pt),-Math.cos(pt),-.42]).applyQuaternion(w)),Ot=gt.s(wt,gt.e(Rt,gt.p(wt,Rt)));Ot=gt.n(Ot);let se=Ht((st*st+_t*_t-nt*nt)/(2*st*_t),-1,1),Wt=st*se,be=st*Math.sqrt(1-se*se),Me=gt.m(gt.m(Mt,gt.e(Rt,Wt)),gt.e(Ot,be+2)),ge=qe([Mt,Me,et],24);this.ombros[F]={S:Mt,E:Me,W:et},D.pele.segue(ge,Ot),D.manga&&D.manga.segue(ge,Ot),D.punho&&D.punho.segue(ge,Ot);let Te=gt.x(k,q),Yt=new Ce().makeBasis(vn(Te),vn(k),vn(q));D.mao.G.position.set(...et),D.mao.G.quaternion.setFromRotationMatrix(Yt),D.mao.forma(V),D.W=et,D.palma=gt.m(et,gt.m(gt.e(k,34),gt.e(q,14))),D.d=k,D.n=q,D.x=gt.e(Te,-G)});let C=[];if(this.per.forEach((D,F)=>{let G=D.s,N=gt.m(Ci(vn([G*41*d,-18,0]).applyQuaternion(f)),Ci(v)),z=h[F]||{},X=z.p||[G*48*d,0,0],V=z.r||[0,G*.22,0],Q=Ro(V[0],V[1],V[2]||0),k=[Math.sin(V[1])*(V[0]>0?58:-34),0,Math.cos(V[1])*(V[0]>0?58:-34)],q=gt.m(gt.m(X,k),Ci(vn([0,48,V[0]>0?-58:34]).applyQuaternion(Q))),et=114,st=112,nt=gt.s(q,N),ut=Ht(gt.c(nt),60,et+st-.3),_t=gt.n(nt),ot=vn([G*(z.j===void 0?.16:z.j),0,1]).applyQuaternion(new Be().slerp(f,.6)),Mt=Ci(ot);Mt=gt.n(gt.s(Mt,gt.e(_t,gt.p(Mt,_t))));let Rt=Ht((et*et+ut*ut-st*st)/(2*et*ut),-1,1),pt=gt.m(gt.m(N,gt.e(_t,et*Rt)),gt.e(Mt,et*Math.sqrt(1-Rt*Rt))),wt=x.saia||x.bermuda?0:-14,Ot=gt.m(q,gt.e(gt.n(gt.s(q,pt)),-wt*-1*-1));D.t.segue(qe([N,pt,x.saia||x.bermuda?gt.m(q,[0,-10,0]):gt.m(q,[0,-16,0])],22),Mt),D.b&&D.b.segue(qe([N,pt,q],22),Mt),D.pe.position.set(...q),D.pe.quaternion.copy(Q),C.push({H:N,J:pt,A:q})}),this.pj=C,this.saia){let D=x.saiaL||250,F=x.roda||150,G=O(0,366,0),N=u.x||0,z=u.z||0,X=u.g||0,V=u.f||0,Q=new J,k=ut=>C.map(({H:_t,J:ot,A:Mt})=>ut>ot[1]?gt.l(_t,ot,Ht((_t[1]-ut)/(_t[1]-ot[1]||1))):gt.l(ot,Mt,Ht((ot[1]-ut)/(ot[1]-Mt[1]||1)))),q=x.pregas||9,et=(x.mulher?79:90)*d+3,st=(x.mulher?64:70)*d+3,nt=(ut,_t,ot=0)=>{let Mt=ut*ie+X*_t*_t,Rt=366-D*_t,pt=Math.pow(_t,.8),wt=Ft(et,F,pt)+(ot||0),Ot=Ft(st,F*.86,pt)+(ot||0),se=(4+15*_t)*_t*Math.sin(Mt*q+1.3*Math.sin(Mt*2+V)+V*.7)+g*10*_t*_t*Math.sin(Mt*3+V*3),Wt=Math.sin(Mt),be=Math.cos(Mt);Q.set(Wt*(wt+se),Rt-366+3*_t*Math.cos(Mt*q),be*(Ot+se)).applyQuaternion(S.slerpQuaternions(new Be,f,1-.55*_t));let Me=G[0]+(1-_t*.55)*0+Q.x+N*_t*_t,ge=G[1]+Q.y,Te=G[2]+Q.z+z*_t*_t,Yt=(xt,ct)=>Wt*(xt-G[0]-N*_t*_t)+be*(ct-G[2]-z*_t*_t),L=-1e9,Tt=(xt,ct)=>{let ue=Yt(xt[0],xt[2])+ct;ue>L&&(L=ue)};for(let xt of k(ge))Tt(xt,30+12*_t);for(let xt of k(ge-15))Tt(xt,27+10*_t);for(let xt of k(ge+15))Tt(xt,27+10*_t);for(let{J:xt}of C){let ct=Math.abs(ge-xt[1]);ct<37&&Tt(xt,Math.sqrt(1369-ct*ct)+2)}L+=ot||0;let Dt=Yt(Me,Te);return L>Dt&&(Me+=Wt*(L-Dt),Te+=be*(L-Dt)),[Me,Math.max(ge,6),Te]};this.saia.forma(nt),this.barra&&this.barra.forma((ut,_t)=>nt(ut,(x.renda?.93:.885)+_t*(x.renda?.1+.018*Math.abs(Math.sin(ut*le*42)):.125),[1,5,5,5,1][Math.round(_t*4)]))}if(this.capa){let D=u.cx||0,F=u.cz||0,G=u.g||0,N=u.f||0,z=x.capaA||1.18,X=new J,V=x.capaL||530,Q=O(0,566,-6);this.capa.forma((k,q)=>{let et=k*2-1,st=le+et*(le-Ft(.8,z,Nt(0,.35,q))),nt=Nt(0,.16,q),ut=Ft(58,112,nt)+Ft(0,74,q),_t=Ft(50,74,nt)+Ft(0,62,q),ot=(2+13*q)*Math.sin(et*17+Math.sin(et*5+N)*1.1+N*.5)*Nt(.05,.4,q),Mt=-V*q-14*nt+6*Math.abs(et),Rt=1-.75*q;X.set(Math.sin(st)*(ut+ot),0,Math.cos(st)*(_t+ot)+-8*q).applyQuaternion(S.slerpQuaternions(new Be,M,Rt));let pt=gt.l(Q,[Ft(Q[0],v.x,.6),0,Ft(Q[2],v.z,.6)],0),wt=vn([0,Mt,0]).applyQuaternion(S.slerpQuaternions(new Be,M,Rt*.55*(1-q*.7)));return[pt[0]+X.x+wt.x+D*q*q,Math.max(Q[1]+X.y+wt.y,5+4*Math.sin(et*20)),pt[2]+X.z+wt.z+F*q*q]}),this.forro.g.attributes.position.needsUpdate=this.forro.g.attributes.normal.needsUpdate=!0}this.G.position.set(t[0],t[1],t[2]),this.G.rotation.y=e}},ug=i=>i;var _r=null,gu=null;function _u(i,t){let e=new Uint8Array(i*i*4);for(let s=0;s<i;s++)for(let r=0;r<i;r++){let a=Ht(t(r/i,s/i)*.5+.5)*255|0,o=(s*i+r)*4;e[o]=e[o+1]=e[o+2]=a,e[o+3]=255}let n=new yi(e,i,i);return n.wrapS=n.wrapT=xi,n.magFilter=Ve,n.minFilter=li,n.generateMipmaps=!0,n.needsUpdate=!0,n}var Po=(i,t,e,n)=>{let s=i*Math.PI*2,r=t*Math.PI*2,a=e/6.2832;return Pe(Math.cos(s)*a+n,Math.sin(s)*a+Math.cos(r)*a*.7,Math.sin(r)*a+n*2)};function vu(){_r=_r||_u(256,(e,n)=>Po(e,n,5,3)*.75+Po(e,n,14,9)*.22+Po(e,n,40,21)*.1),gu=gu||_u(128,(e,n)=>Po(e,n,8,5)*.45+.22*Math.sin(e*xu*32)*Math.sin(n*xu*32));let i=e=>new oi({vertexColors:!0,roughness:.6,metalness:0,bumpMap:_r,bumpScale:2.2,side:On,...e}),t={bumpMap:null};return{pele:i({roughness:.56,sheen:.35,sheenRoughness:.6,sheenColor:new ne("#ff9a6a"),bumpScale:1.7}),pele2:i({...t,roughness:.58,side:hn}),olho:i({...t,roughness:.16,clearcoat:.6,clearcoatRoughness:.12}),luzinha:new Bi({color:"#ffffff"}),dentro:i({...t,roughness:.5,side:hn}),labio:i({...t,roughness:.38}),cabelo:i({roughness:.72,bumpScale:2.4}),fosco:i({...t,roughness:.95,specularIntensity:.25}),pano:i({roughness:.8,bumpMap:_r,bumpScale:2.6}),pano2:i({roughness:.8,bumpMap:_r,bumpScale:2.6,side:hn,shadowSide:Je}),feltro:i({roughness:.86,bumpScale:2}),sapato:i({roughness:.34,bumpScale:1.2,clearcoat:.35,clearcoatRoughness:.3}),capaF:i({roughness:.8,bumpScale:2.4,side:On}),capaT:i({roughness:.62,bumpScale:2,side:Je,sheen:.4,sheenColor:new ne("#ff6a5a")}),metal:i({...t,roughness:.3,metalness:.45}),cera:i({roughness:.42,sheen:.5,sheenColor:new ne("#ffd9a0")}),luzcel:new Bi({vertexColors:!0}),ouro:new oi({color:"#e2a93a",roughness:.32,metalness:.55}),armacao:new oi({color:"#2a1a14",roughness:.35})}}var xu=Math.PI*2;var Ut={ela:{mand:93,pele:"#9a5a34",mulher:1,cabelo:"black",corC:"#1d120e",brinco:1,iris:"#4a2614",roupa:"vestido",cor:"#fbf6ea",cor2:"#e0a92e",gola2:"#ffffff",manga:"bufa",saia:1,corS:"#fbf6ea",barra:"#ffffff",renda:1,roda:150,saiaL:238,pe:"sandalia",sapato:"#c08a48",guias:[["#ffffff","#ffffff","#ffffff","#7fc4e0"]]},exu:{mand:95,nar:1.05,quei:1.08,pele:"#784730",cabelo:"curto",corC:"#120c0a",barba:"cavanhaque",chapeu:"cartola",fita:"#b51a1a",iris:"#3a1c10",roupa:"terno",cor:"#1d1819",colete:"#8f1218",camisaC:"#141011",lapela:"#a5181d",botao:"#d9a441",gravata:"#0f0b0b",calca:"#1b1617",pe:"sapato",sapato:"#141010",capa:"#171213",forro:"#b01a1f",golaCapa:"#171213",faixa:"#b51a1a",guias:[["#c01d1a","#141010"]],olhoAberto:.86},ze:{mand:93,nar:1.02,quei:1.1,pele:"#8a5533",cabelo:"curto",corC:"#120c0a",barba:"bigode",barbaFeita:1,chapeu:"panama",fita:"#c01d1a",iris:"#3a1c10",roupa:"terno",cor:"#f8f0de",colete:"#fffaf0",camisaC:"#ffffff",botao:"#e2c48a",gravata:"#c01d1a",lenco:"#c01d1a",punho:"#ffffff",calca:"#f5ecd8",pe:"sapato",sapato:"#fbf6ea",sapato2:"#a81c1a",olhoAberto:.84},eu:{mand:92,nar:.95,pele:"#b57549",cabelo:"curto",corC:"#1c120d",iris:"#4a2a16",roupa:"camisa",cor:"#2f9c98",cor2:"#2f9c98",manga:"media",mangaL:1.05,botao:"#f6ecd6",calca:"#c9a566",pe:"tenis",sapato:"#d9543a",barbaFeita:.5},dona:{mand:95,boch:1.12,pele:"#b06f45",mulher:1,cabelo:"coque",corC:"#2a1810",brinco:1,iris:"#4f2c16",roupa:"camiseta",decote:548,cor:"#2f9a78",dentro:1,manga:"media",saia:1,corS:"#f3e3c4",barra:"#e0803a",roda:146,saiaL:246,pe:"sandalia",sapato:"#8a4a2a"},vovo:{boch:1.15,mand:102,nar:1.05,esc:.93,pele:"#8a5532",mulher:1,velho:1,cabelo:"coque",corC:"#e6e0d6",corS2:1,oculos:1,brinco:1,roupa:"vestido",cor:"#a58ac8",cor2:"#7c62a8",gola2:"#fbf6ea",manga:"media",saia:1,corS:"#a58ac8",barra:"#7c62a8",roda:142,saiaL:250,pe:"sapato",sapato:"#5a3a2a",barriga:.6},velho:{nar:1.18,mand:98,boch:1.1,esc:.95,pele:"#74472b",velho:1,cabelo:"careca",corC:"#f1ede4",barba:"cheia",chapeu:"palha",roupa:"camisa",cor:"#fffaf0",botao:"#e8dcc4",calca:"#f6eedd",manga:"media",pe:"sandalia",sapato:"#8a5a34",guias:[["#ffffff","#141010","#ffffff"]]},mae:{mand:102,boch:1.2,nar:1.1,esc:.97,pele:"#84502f",mulher:1,velho:1,cabelo:"pano",corP:"#fffaf0",corC:"#dcd6cc",brinco:1,roupa:"vestido",cor:"#fffaf0",cor2:"#f1e2bd",gola2:"#ffffff",decote:556,manga:"media",saia:1,corS:"#fffaf0",barra:"#ffffff",renda:1,roda:172,saiaL:262,pe:"sandalia",sapato:"#efe2c8",barriga:.5,guias:[["#ffffff","#5fb0dc","#ffffff"],["#d23a2a","#ffffff","#f0c23a","#ffffff"]]},garcom:{nar:.8,mand:89,pele:"#d9a074",cabelo:"curto",corC:"#4a2c18",iris:"#5a4a2a",roupa:"colete",cor:"#2b2326",camisaC:"#fbf6ea",mangaC:"#fbf6ea",gravata:"borboleta",calca:"#2b2326",avental:"#fbf6ea",pe:"sapato",sapato:"#17110f"},doutor:{nar:1.12,mand:100,pele:"#6b4028",cabelo:"curto",corC:"#17100d",barba:"cheia",oculos:1,iris:"#3a1c10",roupa:"jaleco",cor:"#fbfbf6",camisaC:"#8fc0d8",gravata:"#2f5f9c",calca:"#46566b",pe:"sapato",sapato:"#2a1d18"},amiga:{nar:.76,mand:88,olhoR:35,pele:"#e0ac80",mulher:1,cabelo:"longo",corC:"#5a3318",iris:"#6a4a22",roupa:"camiseta",cor:"#e0607a",calca:"#4a5f8a",dentro:1,cinto:"#8a4a2a",pe:"tenis",sapato:"#f3b23a"},amigo:{mand:90,nar:1.1,quei:.9,pele:"#6a3f27",cabelo:"black",corC:"#17100d",iris:"#3a1c10",roupa:"camiseta",cor:"#7a5fb0",calca:"#39404f",pe:"tenis",sapato:"#c2281f"},viz:{mand:103,boch:1.2,nar:1.1,pele:"#95592f",mulher:1,cabelo:"trancas",corC:"#1a110e",brinco:1,iris:"#4a2614",roupa:"camiseta",decote:548,cor:"#e7a62c",dentro:1,saia:1,corS:"#8a3f6b",roda:140,saiaL:240,pe:"sandalia",sapato:"#5a3318",barriga:.5,larg:1.06},dirigente:{mand:103,boch:1.15,nar:1.15,pele:"#84502f",velho:1,cabelo:"careca",corC:"#d8d0c4",barba:"cavanhaque",iris:"#3a1c10",roupa:"bata",cor:"#fffaf0",decote:556,hem:216,manga:"media",calca:"#f6eedd",renda:1,pe:"sandalia",sapato:"#c9ad80",barriga:.6,guias:[["#ffffff","#5fb0dc","#ffffff"],["#d23a2a","#ffffff"]]},filho:{mand:90,nar:1,esc:.92,pele:"#95592f",cabelo:"curto",corC:"#1a110e",iris:"#4a2614",roupa:"camiseta",cor:"#e08a2f",calca:"#3f5a8a",pe:"tenis",sapato:"#fbf5e8"},pessoa1:{nar:.8,mand:92,pele:"#c98f63",cabelo:"curto",corC:"#3a2415",iris:"#5a3c1e",roupa:"camisa",cor:"#fbf7ee",calca:"#e8e0cf",pe:"sapato",sapato:"#8a6a4a"},pessoa2:{mand:94,nar:1.05,pele:"#7a4a2c",mulher:1,cabelo:"trancas",corC:"#17100d",brinco:1,roupa:"vestido",cor:"#fff8ea",cor2:"#7fb3c8",manga:"curta",saia:1,corS:"#fff8ea",barra:"#7fb3c8",roda:140,pe:"sandalia",sapato:"#c79a5b"},pessoa3:{nar:.74,mand:86,olhoR:35,pele:"#e4b48a",mulher:1,cabelo:"longo",corC:"#7a4a22",brinco:1,iris:"#5f6a3a",roupa:"vestido",cor:"#fdf6e6",cor2:"#e8a0a0",manga:"curta",saia:1,corS:"#fdf6e6",barra:"#e8a0a0",roda:146,pe:"sandalia",sapato:"#c79a5b"}};Ut.pessoa4={pele:"#95592f",mand:98,nar:1.08,cabelo:"careca",corC:"#1a110e",barba:"cheia",iris:"#3a1c10",roupa:"camiseta",cor:"#f6f0e2",calca:"#d9cfba",pe:"sandalia",sapato:"#6b4a2f"};Ut.pessoa5={pele:"#6a3f27",mand:90,cabelo:"black",corC:"#17100d",iris:"#3a1c10",roupa:"camisa",cor:"#f8f3e6",manga:"media",calca:"#efe8d8",pe:"tenis",sapato:"#7a5535"};Ut.vovo2={...Ut.vovo,cor:"#fbf5ea",cor2:"#e4d4b4",corS:"#f6f0e2",barra:"#e4d4b4"};Ut.euB={...Ut.eu,cor:"#fdfbf4",cor2:"#fdfbf4",botao:"#d9ccb4",calca:"#3a4a63"};Ut.zeC={...Ut.ze,chapeu:null};Ut.senhor={mand:94,nar:1.12,boch:.95,esc:.96,pele:"#c48c60",velho:1,cabelo:"careca",corC:"#a39c90",corSob:"#8f887c",barba:"cheia",iris:"#5a4632",roupa:"camisa",cor:"#7f8a78",botao:"#4a4a40",calca:"#5a5348",manga:"longa",pe:"sapato",sapato:"#4a3a2c"};Ut.amigoB={...Ut.amigo,roupa:"camisa",cor:"#fffaf0",cor2:"#fffaf0",botao:"#d9ccb4",manga:"media",calca:"#f1e8d4",pe:"sandalia",sapato:"#8a5a34",guias:[["#6b3a1c","#6b3a1c","#ffffff"]]};Ut.vizN={...Ut.viz,cor:"#fff8ea",corS:"#b8322c",barra:"#fff1d6",guias:[["#ffffff","#ffffff","#7fc4e0"]]};Ut.ogan={...Ut.pessoa5,roupa:"bata",cor:"#fffaf0",decote:556,hem:232,manga:"media",guias:[["#ffffff","#5fb0dc"]]};Ut.filhoO={...Ut.filho,cor:"#f08a2a",guias:[["#2f8f4a","#2f8f4a","#ffffff"]]};Ut.cac1={...Ut.amigo,roupa:"bata",cor:"#8c4a8e",cor2:"#8c4a8e",decote:556,hem:226,manga:"media",calca:"#4a2f2a",pe:"sandalia",sapato:"#6b3a1c"};Ut.cac2={mand:100,nar:1.12,pele:"#6b4028",cabelo:"curto",corC:"#17100d",barba:"cheia",iris:"#3a1c10",roupa:"bata",cor:"#d1622a",decote:556,hem:226,manga:"media",calca:"#4a2f2a",pe:"sandalia",sapato:"#6b3a1c"};Ut.cac3={mand:92,nar:1.1,pele:"#5f3822",cabelo:"careca",corC:"#17100d",barba:"cavanhaque",iris:"#3a1c10",roupa:"bata",cor:"#2f7f8c",decote:556,hem:226,manga:"media",calca:"#4a2f2a",pe:"sandalia",sapato:"#6b3a1c"};Ut.moca={...Ut.amiga,nar:.98,mand:91,pele:"#a4643d",corC:"#1c110c",iris:"#4a2614",cor:"#fff4e0",calca:"#33304a",cinto:"#1c1214",sapato:"#c01d1a",brinco:1,guias:[["#c01d1a","#1c1214"]]};Ut.zeM={mand:93,nar:1.02,quei:1.1,pele:"#8a5533",cabelo:"curto",corC:"#120c0a",barba:"bigode",barbaFeita:1,chapeu:"palha",fita:"#c01d1a",iris:"#3a1c10",roupa:"camisa",cor:"#fbf3df",cor2:"#fbf3df",botao:"#c9a878",manga:"media",mangaL:1.05,calca:"#c79a62",pe:"sandalia",sapato:"#7a4a28",faixa:"#c01d1a",olhoAberto:.88};Ut.tata={mand:99,nar:1.14,boch:1.05,pele:"#5f3822",cabelo:"curto",corC:"#8d877e",iris:"#3a1c10",roupa:"camisa",cor:"#fffaf0",cor2:"#fffaf0",botao:"#d9ccb4",manga:"longa",calca:"#f6eedd",pe:"sapato",sapato:"#f1e6d0",guias:[["#ffffff","#5fb0dc","#ffffff"],["#ffffff"]]};Ut.pas1={mand:94,nar:.92,pele:"#d2a077",cabelo:"curto",corC:"#3a2415",iris:"#5a3c1e",roupa:"terno",cor:"#3f6f9a",colete:"#325a80",camisaC:"#fdf3df",botao:"#f1d9a0",gravata:"#d8402a",calca:"#3a668f",pe:"sapato",sapato:"#5a3a22"};Ut.pas1B={...Ut.pas1,cor:"#fffaf0",colete:"#fbf3e0",calca:"#f6eedd",gravata:"#e9dcc2",sapato:"#efe2c8"};Ut.pas2={mand:92,nar:.95,pele:"#a4643d",mulher:1,cabelo:"coque",corC:"#1c110c",brinco:1,batom:"#b3262a",iris:"#4a2614",roupa:"vestido",cor:"#d8402f",cor2:"#ffcf5a",gola2:"#ffcf5a",manga:"curta",saia:1,corS:"#d8402f",barra:"#ffcf5a",roda:166,saiaL:236,pe:"sandalia",sapato:"#7a2a20"};Ut.pas2B={...Ut.pas2,cor:"#fffaf0",cor2:"#f3e4c4",gola2:"#ffffff",corS:"#fffaf0",barra:"#f3e4c4",sapato:"#efe2c8"};Ut.pas3={mand:91,nar:1.08,pele:"#7a4a2c",cabelo:"curto",corC:"#17100d",iris:"#3a1c10",roupa:"camisa",cor:"#f0a92e",cor2:"#f0a92e",botao:"#7a3a1c",manga:"media",mangaL:1.05,calca:"#2f7f74",pe:"sapato",sapato:"#5a3a22"};Ut.pas3B={...Ut.pas3,cor:"#fffaf0",cor2:"#fffaf0",botao:"#e2d3b4",calca:"#f6eedd",sapato:"#efe2c8"};Ut.hoje={...Ut.amiga,nar:1,mand:92,pele:"#8a5533",cabelo:"black",corC:"#1d120e",iris:"#4a2614",brinco:1,cor:"#e0457a",calca:"#35507e",cinto:"#f3b23a",sapato:"#fbf5e8"};Ut.hojeB={...Ut.hoje,cor:"#fffdf6",calca:"#fbf3e2",cinto:"#e9dcc2"};Ut.ere={esc:.7,cabE:1.3,mand:96,boch:1.32,nar:.86,olhoR:37,pele:"#95592f",cabelo:"curto",corC:"#1a110e",iris:"#4a2614",roupa:"camiseta",cor:"#6fc7ee",calca:"#ff86b4",bermuda:1,pe:"descalco",guias:[["#ff9ec4","#ffffff","#7fd0f0","#ffffff"]]};Ut.mirim={esc:.7,cabE:1.3,mand:95,boch:1.26,nar:.9,olhoR:36,pele:"#784730",cabelo:"curto",corC:"#120c0a",iris:"#3a1c10",chapeu:"cartola",fita:"#c01d1a",roupa:"camiseta",cor:"#241d20",calca:"#b01a1f",bermuda:1,pe:"descalco",capa:"#1c1518",forro:"#c01d1a",golaCapa:"#1c1518",capaL:420,guias:[["#c01d1a","#141010"]]};Ut.sIem={...Ut.pessoa2,cor:"#fffaf0",cor2:"#6fc0e0",corS:"#fffaf0",barra:"#6fc0e0",guias:[["#bfe6f5","#ffffff","#6fc0e0","#ffffff"]]};Ut.sIan={...Ut.ela,cor2:"#e0662a",barra:"#f3c25a",guias:[["#e0662a","#ffb84a"]]};Ut.sOgu={...Ut.amigo,roupa:"camisa",cor:"#fffaf0",cor2:"#fffaf0",botao:"#d9ccb4",manga:"media",calca:"#f1e8d4",pe:"sandalia",sapato:"#8a5a34",cabelo:"curto",barba:"cavanhaque",guias:[["#c8231d","#c8231d","#ffffff"]]};Ut.sOxu={...Ut.mae,velho:0,mand:94,boch:1.1,nar:1,barriga:.2,esc:1,cabelo:"pano",corP:"#f3c33c",cor2:"#f3c33c",barra:"#f3c33c",guias:[["#f0b42a","#ffe08a"]]};Ut.sOxa={...Ut.dirigente,guias:[["#ffffff"],["#ffffff","#f4ecd8"]]};Ut.mora={...Ut.viz,mand:97,cabelo:"coque",cor:"#f6efe0",decote:548,corS:"#d8593a",barra:"#ffd06a",guias:[["#c8231d","#ffffff"]]};Ut.menina={esc:.66,cabE:1.32,mand:94,boch:1.3,nar:.84,olhoR:37,pele:"#8a5533",mulher:1,cabelo:"black",corC:"#1d120e",iris:"#4a2614",roupa:"vestido",cor:"#ffcf4a",cor2:"#ffffff",gola2:"#ffffff",manga:"curta",saia:1,corS:"#ffcf4a",barra:"#ffffff",roda:150,saiaL:210,pe:"sandalia",sapato:"#e0662a"};Ut.mirimS={...Ut.mirim,chapeu:null};Ut.mac={mand:97,nar:1.08,pele:"#7a4a2c",cabelo:"trancas",corC:"#17100d",barba:"cavanhaque",iris:"#3a1c10",roupa:"camisa",cor:"#fffaf0",cor2:"#fffaf0",botao:"#d9ccb4",manga:"media",mangaL:1.05,calca:"#2f4a86",pe:"tenis",sapato:"#ff5a3c",guias:[["#c8231d","#ffffff","#2f6fb4","#ffffff","#f0b42a"]]};Ut.toc={mand:98,nar:1.14,boch:1.05,pele:"#5f3822",velho:1,cabelo:"curto",corC:"#b9b1a4",barba:"bigode",corSob:"#b9b1a4",chapeu:"palha",fita:"#2a1a14",iris:"#3a1c10",roupa:"colete",cor:"#7a2f22",camisaC:"#fff3da",mangaC:"#fff3da",gravata:"borboleta",calca:"#3a2f2c",pe:"sapato",sapato:"#1f1512"};Ut.ond2={mand:92,nar:.98,boch:1.06,pele:"#9a5f38",mulher:1,cabelo:"black",corC:"#1a110e",brinco:1,iris:"#4a2614",roupa:"vestido",cor:"#fffdf6",cor2:"#2fb3c4",gola2:"#ffffff",manga:"curta",saia:1,corS:"#fffdf6",barra:"#2fb3c4",roda:150,saiaL:222,pe:"descalco",rosa:"#fff6e4",guias:[["#bfe6f5","#ffffff","#6fc0e0","#ffffff"]]};Ut.ond1={mand:95,nar:1.08,pele:"#6a3f27",cabelo:"curto",corC:"#17100d",iris:"#3a1c10",roupa:"camisa",cor:"#fffdf6",cor2:"#fffdf6",botao:"#d9ccb4",manga:"media",calca:"#fbf3e2",bermuda:1,pe:"descalco",guias:[["#ffffff","#5fb0dc","#ffffff"]]};Ut.pgira={mand:93,nar:1,boch:1.02,pele:"#8a5533",mulher:1,cabelo:"longo",corC:"#17100d",brinco:1,batom:"#a80f1d",iris:"#3a1c10",roupa:"vestido",cor:"#b8111f",cor2:"#17100f",gola2:"#17100f",manga:"media",saia:1,corS:"#b8111f",barra:"#17100f",renda:1,roda:178,saiaL:262,pe:"sandalia",sapato:"#17100f",rosa:"#ff2f45",olhoAberto:.92,guias:[["#c01d1a","#141010"]]};Ut.nina={mand:92,nar:.95,boch:1.1,pele:"#b57549",mulher:1,cabelo:"coque",corC:"#3a1f14",brinco:1,iris:"#5a3418",roupa:"camiseta",decote:548,cor:"#f5b52e",dentro:1,manga:"media",saia:1,corS:"#33406e",barra:"#f5b52e",roda:140,saiaL:244,pe:"sandalia",sapato:"#7a3a1c"};Ut.quim={mand:91,nar:.96,pele:"#8a5533",mulher:1,cabelo:"black",corC:"#17100d",oculos:1,brinco:1,iris:"#4a2614",roupa:"jaleco",cor:"#fbfdff",camisaC:"#ffd24a",calca:"#34507a",pe:"tenis",sapato:"#ff6a4a"};Ut.leo={mand:96,nar:1.06,boch:1.04,pele:"#a4643d",cabelo:"curto",corC:"#1c110c",barbaFeita:.8,iris:"#4a2614",roupa:"camiseta",cor:"#e4572e",calca:"#39486b",pe:"tenis",sapato:"#fbf5e8"};Ut.foto={mand:101,nar:.9,quei:1.08,pele:"#d2a077",cabelo:"curto",corC:"#6b4a2a",iris:"#5a4a2a",roupa:"terno",cor:"#6b4f8a",colete:"#5a4076",camisaC:"#f3e6c8",botao:"#e2c48a",gravata:"#3f9a7a",calca:"#544070",pe:"sapato",sapato:"#2a1a22"};Ut.oya={mand:92,nar:1.02,boch:1.02,pele:"#8a4f2e",mulher:1,cabelo:"black",corC:"#1a100d",brinco:1,iris:"#4a2614",roupa:"vestido",cor:"#d8402a",cor2:"#f3b03a",gola2:"#f3b03a",manga:"bufa",saia:1,corS:"#d8402a",barra:"#f3b03a",roda:214,saiaL:322,pe:"descalco",ade:"#f0bc4a",guias:[["#c8462a","#ffb84a"],["#7a2a1a","#e0662a"]]};Ut.mino={...Ut.ere,pele:"#7a4a2c",cor:"#fff3da",calca:"#c9702f",guias:[["#e0662a","#ffb84a"]]};var Vn=(i,t,e,n,s,r,a)=>{let o=Math.abs(i)-n+a,c=Math.abs(t)-s+a,l=Math.abs(e)-r+a;return Math.hypot(Math.max(o,0),Math.max(c,0),Math.max(l,0))+Math.min(Math.max(o,c,l),0)-a},Ri=[0,34,19],al={chave(i){let t=new re,e="#e6b03c",n=(r,a,o)=>{let c=Ie(r,a,o,-36,0,0,120,0,0,9.5,8.5);return c=ee(c,Math.hypot(Math.hypot(r+62,a)-30,o)-10.5,8),c=ee(c,Math.hypot(Math.hypot(r+34,a)-13,o)-4,6),c=ee(c,Vn(r-104,a-22,o,7,20,5.5,2.5),5),c=ee(c,Vn(r-84,a-17,o,6,14,5.5,2.5),5),c=ee(c,Vn(r-119,a-15,o,5,13,5.5,2.5),4),c+.5*Pe(r/9,a/9,o/9)},s=new jt(me(n,[-112,-48,-18,136,52,18],3.6,{pinta:()=>dt(e),ao:8}),i.metal);return t.add(s),t.position.set(...Ri),t.userData.ponta=[128,0,0],t},vela(i,{h:t=150,cera:e="#fdf6e6"}={}){let n=new re,s=new jt(me((a,o,c)=>{let l=Math.hypot(o,c),h=Math.max(l-17,Math.abs(a-t*.32)-t*.5)-2;return h=ee(h,ve(a,o,c,t*.8,0,0,8,18,18),5),[[.6,1,5],[2.4,.7,7],[4.4,.9,6]].forEach(([p,u,m])=>{h=ee(h,Ie(a,o,c,t*.8,Math.cos(p)*17,Math.sin(p)*17,t*(.8-.42*u),Math.cos(p)*18.5,Math.sin(p)*18.5,m*.8,m),6)}),h+.6*Pe(a/12,o/12,c/12)},[-t*.24,-30,-30,t*.9,30,30],3.8,{pinta:()=>dt(e),ao:8}),i.cera);n.add(s);let r=new jt(me((a,o,c)=>Ie(a,o,c,t*.8,0,0,t*.8+17,2,0,2.6,2),[t*.76,-8,-8,t*.8+24,10,8],1.6,{pinta:()=>dt("#1a1210")}),i.fosco);return n.add(r),n.position.set(...Ri),n.userData.ponta=[t*.8+22,2,0],n},comanda(i){let t=new re,e=(n,s,r,a,o=i.pano)=>{let c=new jt(me(n,s,r,{pinta:()=>dt(a),ao:8}),o);return t.add(c),c};return e((n,s,r)=>Vn(n,s,r,66,88,7,3),[-72,-94,-12,72,94,12],4,"#7a4222"),e((n,s,r)=>Vn(n,s+2,r-9,58,78,4,1.5)+.4*Pe(n/14,s/14,2),[-64,-86,2,64,82,16],3.4,"#fdf6e4"),e((n,s,r)=>Vn(n,s-80,r-13,24,10,6,3),[-30,66,2,30,96,24],3,"#c9a23c",i.metal),[[1,46,30,.8],[1,20,40,1],[1,-6,34,.9],[1,-32,38,1]].forEach(([,n,s,r],a)=>e((o,c,l)=>Math.max(Ie(o,c,l,-s,n+2*Math.sin(a),13.4,s*r,n-2*Math.sin(a*2),13.4,2.2,2.2),-(l-11)),[-50,n-8,9,50,n+8,18],2.2,"#8a6a5a",i.fosco)),t.position.set(22,58,24),t.rotation.set(-.12,0,-.12),t},lapis(i){let t=new re,e=(n,s,r)=>{t.add(new jt(me(n,s,2.6,{pinta:()=>dt(r),ao:6}),i.pano))};return e((n,s,r)=>Ie(n,s,r,-54,0,0,34,0,0,5.2,5.2),[-62,-9,-9,42,9,9],"#d8402a"),e((n,s,r)=>Ie(n,s,r,-56,0,0,-72,0,0,5,1.4),[-78,-8,-8,-50,8,8],"#f0d2a0"),e((n,s,r)=>Ie(n,s,r,-70,0,0,-77,0,0,2.4,1),[-82,-5,-5,-66,5,5],"#1a1210"),t.position.set(14,62,24),t.rotation.set(0,-.5,.75),t.userData.ponta=[-78,0,0],t},celular(i){let t=new re;return t.add(new jt(me((e,n,s)=>Vn(e,n,s,36,68,6,5),[-42,-74,-10,42,74,10],3.4,{pinta:()=>dt("#1a1a22"),ao:6}),i.olho)),t.add(new jt(me((e,n,s)=>Vn(e,n,s+6,31,60,2.4,1.5),[-36,-66,-12,36,66,0],3,{pinta:()=>dt("#a8d8ff")}),i.luzcel)),t.position.set(8,62,24),t},mala(i){let t=new re,e=(n,s,r,a,o=i.pano)=>t.add(new jt(me(n,s,r,{pinta:typeof a=="function"?a:()=>dt(a),ao:16}),o));return e((n,s,r)=>Vn(n,s,r,150,108,46,24)+1.4*Pe(n/30,s/30,r/30),[-162,-120,-58,162,120,58],6.5,"#8a4a2a"),[-1,1].forEach(n=>e((s,r,a)=>Vn(s-n*88,r,a,13,112,50,8),[n*88-20,-122,-60,n*88+20,122,60],5,"#d8a45c")),e((n,s,r)=>{let a=Math.hypot(Math.max(Math.abs(n)-34,0),s-112);return Math.hypot(Math.abs(a)-24,r)-7.5+(s<106?20:0)},[-74,100,-14,74,150,14],4,"#5a2f1c"),e((n,s,r)=>Vn(n,s-60,r-48,20,14,8,4),[-26,40,36,26,80,62],3.6,"#e2b04a",i.metal),t},pao(i,{meio:t=0}={}){let e=new re,n=new jt(me((s,r,a)=>{let o=t?s-26:s,c=ve(o,r,a,0,0,0,52,30,30);return[-24,0,24].forEach(l=>{c=En(c,Ie(o,r,a,l-8,-14,30,l+8,14,30,5,5),5)}),c+=.8*Pe(o/14,r/14,a/14),t?de(c,o-1.5*Pe(r/7,a/7,3),2):c},[-60,-38,-38,60,38,40],3.6,{pinta:(s,r,a)=>t&&s>22?ae(dt("#f7e3b8"),dt("#e8c98e"),.5+.5*Pe(r/6,a/6,1)):ae(dt("#c98a3e"),dt("#f0cf90"),Nt(24,32,a)*.6)}),i.pano);return t&&(n.rotation.z=le),e.add(n),e.position.set(t?0:6,t?40:46,34),e},bandeja(i){let t=new re,e=(n,s,r,a,o)=>{let c=new jt(me(n,s,r,{pinta:()=>dt(a),ao:8}),o);return t.add(c),c};return e((n,s,r)=>ee(Math.hypot(Math.max(Math.hypot(n,s)-96,0),r)-3.6,Math.hypot(Math.hypot(n,s)-98,r-5)-4.6,5),[-108,-108,-10,108,108,16],4,"#cfd6dc",i.metal),e((n,s,r)=>{let a=Math.hypot(n+30,s),o=26+(r-10)*.16,c=Math.max(a-o,Math.abs(r-30)-22)-2;return c=Math.max(c,-(Math.hypot(a-0,Math.max(0,20-r))-o+6)),ee(c,Math.hypot(Math.hypot(n+66,r-30)-13,s)-4,3)},[-92,-36,4,8,36,58],3,"#fffaf0",i.olho),e((n,s,r)=>Math.max(Math.hypot(n+30,s)-24,Math.abs(r-42)-2),[-60,-30,36,0,30,48],3,"#4a2412",i.olho),e((n,s,r)=>{let a=Math.hypot(n-42,s+8);return Math.max(Math.abs(a-19-(r-10)*.1)-2.6,Math.abs(r-36)-28)},[10,-40,4,74,24,68],2.8,"#d8f0f4",i.olho),t.position.set(0,26,22),t},fosforo(i){let t=new re;return t.add(new jt(me((e,n,s)=>Ie(e,n,s,-10,0,0,84,0,0,3.2,3),[-16,-6,-6,90,6,6],2,{pinta:()=>dt("#e8c890")}),i.pano)),t.add(new jt(me((e,n,s)=>ve(e,n,s,86,0,0,8,5.4,5.4),[74,-8,-8,98,8,8],2,{pinta:()=>dt("#7a1c14")}),i.pano)),t.position.set(8,62,22),t.userData.ponta=[92,0,0],t},bengala(i,{h:t=330}={}){let e=new re;return e.add(new jt(me((n,s,r)=>{let a=Ie(n,s,r,8,0,0,-t,0,0,9,7)+.9*Pe(n/16,s/9,r/9);return ee(a,Math.max(Math.hypot(Math.hypot(n-6,s-26)-26,r)-9.5,-n-2),6)},[-t-12,-18,-16,48,66,16],4.6,{pinta:()=>dt("#7a4a26")}),i.pano)),e.position.set(...Ri),e},pirulito(i){let t=new re,e=(n,s,r,a,o)=>t.add(new jt(me(n,s,r,{pinta:typeof a=="function"?a:()=>dt(a),ao:6}),o));return e((n,s,r)=>Ie(n,s,r,-30,0,0,120,0,0,5.4,5.4),[-40,-9,-9,130,9,9],2.6,"#fff6e6",i.pano),e((n,s,r)=>ve(n,s,r,172,0,0,62,62,19)+.5*Math.sin(Math.hypot(n-172,s)*.42-Math.atan2(s,n-172)),[104,-68,-24,240,68,24],3.2,(n,s)=>((Math.hypot(n-172,s)/21-Math.atan2(s,n-172)/ie)%1+1)%1<.5?dt("#ff5f9e"):dt("#fff3da"),i.olho),t.position.set(...Ri),t.userData.ponta=[172,0,0],t},flor(i){let t=new re,e=(n,s,r,a,o=i.pano)=>t.add(new jt(me(n,s,r,{pinta:()=>dt(a),ao:6}),o));return e((n,s,r)=>Ie(n,s,r,-46,0,0,150,6,0,5,4),[-56,-10,-10,160,16,10],2.6,"#3f7a3c"),[[150,8,0,1],[112,-24,10,.82],[84,26,8,.74],[176,-14,6,.7]].forEach(([n,s,r,a])=>{e((o,c,l)=>{let h=Math.hypot(o-n,c-s),p=Math.atan2(c-s,o-n),u=(21+7*Math.cos(p*5))*a;return Math.max(h-u,Math.abs(l-r)-7*a)-3},[n-36,s-36,r-14,n+36,s+36,r+14],2.8,"#fffdf4"),e((o,c,l)=>jn(o,c,l,n,s,r+9*a,8*a),[n-12,s-12,r-4,n+12,s+12,r+22],2.4,"#f3c23a")}),t.position.set(...Ri),t.userData.ponta=[150,8,0],t},copo(i){let t=new re;return t.add(new jt(me((e,n,s)=>{let r=Math.hypot(n,s),a=22+e*.07;return Math.max(Math.abs(r-a)-2.6,Math.abs(e-6)-38,-0)-1+0},[-40,-34,-34,52,34,34],3.2,{pinta:()=>dt("#d8f0f4")}),i.olho)),t.position.set(0,36,24),t},recoreco(i){let t=new re,e=n=>Math.max(0,Math.sin(n*.34))*Nt(-62,-46,n)*Nt(196,180,n);return t.add(new jt(me((n,s,r)=>Math.max(Math.hypot(s,r)-27,Math.abs(n-66)-150)-3+6.5*e(n)*Nt(-6,16,r)+.6*Pe(n/16,s/9,r/9),[-92,-36,-36,226,36,36],3.2,{pinta:(n,s,r)=>ae(dt("#c98a42"),dt("#5a2f14"),.85*e(n)*Nt(0,16,r)),ao:12}),i.pano)),[-74,206].forEach(n=>t.add(new jt(me((s,r,a)=>Math.max(Math.hypot(r,a)-31,Math.abs(s-n)-8)-2,[n-13,-36,-36,n+13,36,36],3,{pinta:()=>dt("#c8231d"),ao:8}),i.pano))),t.position.set(0,34,30),t.userData.ponta=[70,0,28],t},vareta(i){let t=new re;return t.add(new jt(me((e,n,s)=>Ie(e,n,s,-64,0,0,168,0,0,6.4,5)+.4*Pe(e/9,n/6,s/6),[-74,-11,-11,178,11,11],2.6,{pinta:()=>dt("#f0d2a0")}),i.pano)),t.position.set(...Ri),t.userData.ponta=[166,0,0],t},chifre(i,{lado:t=1,cor1:e="#3a2418",cor2:n="#ffeec6"}={}){let r=new Uint8Array(16384),a=dt(e),o=dt(n);for(let u=0;u<64;u++)for(let m=0;m<64;m++){let g=u/64,x=m/64*ie,d=.3+.7*Ht(.62+.55*Math.cos(x-1.1)),f=1-.16*(.5+.5*Math.sin(g*92))*Ht(1-g*1.8),M=ae(a,o,Nt(.02,.5,g));for(let A=0;A<3;A++)r[(u*64+m)*4+A]=Math.round(255*Ht(M[A]*d*f));r[(u*64+m)*4+3]=255}let c=new yi(r,64,64);c.wrapS=xi,c.wrapT=bn,c.repeat.set(1/1.2,1/1.601),c.magFilter=c.minFilter=Ve,c.needsUpdate=!0;let l=new re,h=new oi({vertexColors:!0,roughness:.42,emissive:"#ffffff",emissiveMap:c,emissiveIntensity:.95}),p=new Ue(h,{nu:48,nv:20,raio:u=>(27*Math.pow(1-u,.78)+2.2)*(1+.055*Math.sin(u*92)*Ht(1-u*1.8)),pinta:u=>gt.e(ae(a,o,Nt(.02,.5,u)),.5)});return p.segue(qe([[-40,0,t*8],[8,0,t*-6],[66,0,t*-20],[124,0,t*-6],[172,0,t*46],[190,0,t*112]],30),[0,1,0]),l.add(p.malha),l.position.set(...Ri),l.userData.ponta=[190,0,t*112],l},lupa(i){let t=new re;return t.add(new jt(me((e,n,s)=>Ie(e,n,s,-58,0,0,54,0,0,10,8),[-72,-14,-14,66,14,14],3,{pinta:()=>dt("#2a2f3a")}),i.pano)),t.add(new jt(me((e,n,s)=>Math.hypot(Math.hypot(e-122,n)-60,s)-7.5,[50,-72,-12,194,72,12],3.2,{pinta:()=>dt("#ffcf5a"),ao:6}),i.metal)),t.position.set(...Ri),t.userData.ponta=[122,0,0],t},panama(i){return rl(i,"panama","#fbf5e6","#c01d1a")},cartola(i){return rl(i,"cartola","#1c1717","#c01d1a")},palha(i){return rl(i,"palha","#dcb45c","#8a5a2c")}};function rl(i,t,e,n){let s=new re,r=sl[t],[a,o]=r.tira,c=new re;return c.add(new jt(me(r.f,r.b,6.5,{pinta:(l,h,p)=>h>a&&h<o&&Math.hypot(l,p)<r.a+12?dt(n):dt(e),ao:14}),i.pano)),c.position.set(-188,-78,0),s.add(c),s.userData.eixo=c,s.position.set(0,56,12),s}var Cn={raiz:[0,3],giro:[3,1],q:[4,3],qr:[7,3],tr:[10,3],o:[13,2],of:[15,2],cab:[17,3],e:[20,23],d:[43,23],pe:[66,7],pd:[73,7],olhar:[80,2],olho:[82,2],pal:[84,1],sob:[85,3],boca:[88,5]},Fe=93,Cs=new Array(Fe),an=(i,t,e,n,s)=>{let[r,a]=Cn[i];for(let o=0;o<a;o++)Cs[r+o]=[t,e,n,s]};an("raiz",0,1,0,0);an("giro",2.3,.86,0,.02);an("q",2.3,.72,0,0);an("qr",2.4,.74,0,0);an("tr",2.5,.66,0,.05);an("o",3,.7,0,.04);an("of",3,.7,0,.04);an("cab",3.1,.68,0,.02);an("pe",9,1,0,0);an("pd",9,1,0,0);an("olhar",15,1,0,-.09);an("olho",11,.85,0,-.04);an("pal",6,1,0,0);an("sob",7,.75,0,-.04);an("boca",9,.82,0,0);["e","d"].forEach(i=>{let[t]=Cn[i],e=(n,s,r,a,o)=>{for(let c=n;c<n+s;c++)Cs[t+c]=[r,a,0,o]};e(0,3,3.3,.72,.05),e(3,6,3.7,.66,.09),e(9,1,2.6,.9,.04),e(10,8,5,.78,.12),e(18,5,0,1,.03)});var vr={neutro:{olho:1,pal:0,sob:[0,0,0],boca:[1.08,.34,0,0,0]},calmo:{olho:.8,pal:.25,sob:[.1,.2,.2],boca:[1.05,.6,0,0,0]},feliz:{olho:.98,pal:.62,sob:[.45,.1,.4],boca:[1.15,1,.3,0,1]},rindo:{olho:.62,pal:.95,sob:[.7,.2,.5],boca:[1.2,1.05,.62,0,1]},sorri:{olho:.95,pal:.45,sob:[.3,.1,.35],boca:[1.14,1,0,0,0]},serio:{olho:.92,pal:.05,sob:[-.3,-.35,0],boca:[.98,.02,0,0,0]},digno:{olho:.96,pal:.14,sob:[.24,.05,.14],boca:[1.06,.55,0,0,0]},firme:{olho:.94,pal:.14,sob:[-.38,-.62,.1],boca:[1,.1,0,0,0]},medo:{olho:1.32,pal:0,sob:[1,1.05,.2],boca:[.95,-.55,.34,.1,.5]},susto:{olho:1.42,pal:0,sob:[1.45,.6,.5],boca:[.72,-.2,.78,.85,0]},triste:{olho:.74,pal:.05,sob:[.15,1.15,-.1],boca:[.92,-.85,0,0,0]},preocupado:{olho:1.02,pal:0,sob:[.4,1,0],boca:[.9,-.4,0,0,0]},cansado:{olho:.55,pal:.1,sob:[0,.8,-.2],boca:[.95,-.35,.1,.3,0]},fechado:{olho:0,pal:.2,sob:[.05,.25,.1],boca:[1.04,.62,0,0,0]},duvida:{olho:1,pal:.05,sob:[.55,.35,.3],boca:[.72,-.1,0,.1,0]},malandro:{olho:.78,pal:.4,sob:[.15,-.2,.55],boca:[1.12,.95,0,0,0]},oh:{olho:1.2,pal:0,sob:[.9,.3,.5],boca:[.75,.1,.5,.8,0]},esforco:{olho:.55,pal:.5,sob:[-.4,-.3,0],boca:[1.05,-.35,.16,0,1]}},Es=(i,t={})=>({p:[i*132,302,26],d:[i*.06,-1,.16],n:[-i,-.05,-.25],c:.28,f:"solta",livre:1,firme:0,peito:.6,...t}),Rs={parado:()=>({q:[0,0,0],qr:[0,0,0],tr:[0,0,0],o:[0,0],of:[0,0],cab:[0,0,0],e:Es(-1),d:Es(1),pe:{p:[-46,0,0],r:[0,-.24,0]},pd:{p:[46,0,0],r:[0,.24,0]}}),espera:()=>({q:[21,-5,0],qr:[0,.09,.085],tr:[.02,-.06,-.145],o:[.15,-.1],cab:[0,0,.075],e:Es(-1,{p:[-122,300,36]}),d:Es(1,{p:[150,312,6]}),pe:{p:[-60,0,18],r:[0,-.46,0]},pd:{p:[42,0,-4],r:[0,.18,0]}}),peito:()=>({q:[-13,-5,0],qr:[0,-.06,-.05],tr:[.09,.05,.09],o:[.45,.45],of:[.7,.7],cab:[.15,0,.13],e:{p:[-22,474,112],d:[.78,.62,0],n:[.05,0,-1],c:.34,f:"reta",livre:0,peito:1},d:{p:[26,458,124],d:[-.78,.62,0],n:[-.05,0,-1],c:.34,f:"reta",livre:0,peito:1}}),peito1:()=>({q:[14,-4,0],qr:[0,.06,.05],tr:[.05,.1,-.08],o:[.3,0],of:[.5,0],cab:[.09,0,.08],e:{p:[14,476,112],d:[.84,.5,.05],n:[.05,0,-1],c:.34,f:"reta",livre:0,peito:1}}),reza:()=>({q:[0,-4,-6],qr:[.03,0,0],tr:[.12,0,0],o:[.4,.4],of:[.8,.8],cab:[.24,0,0],e:{p:[-13,478,150],d:[.1,1,-.1],n:[1,-.05,.02],c:.42,f:"reta",livre:0,peito:1},d:{p:[13,478,150],d:[-.1,1,-.1],n:[-1,-.05,.02],c:.42,f:"reta",livre:0,peito:1}}),abre:({a:i=1}={})=>({q:[0,5,10],qr:[-.06,0,0],tr:[-.15,0,0],o:[.5,.5],of:[-.2,-.2],cab:[-.09,0,0],e:{p:[-150-66*i,414+34*i,104],d:[-.66,.3,.6],n:[.14,.7,.66],c:.32,f:"aberta",livre:0,peito:.6},d:{p:[150+66*i,414+34*i,104],d:[.66,.3,.6],n:[-.14,.7,.66],c:.32,f:"aberta",livre:0,peito:.6}}),ceu:()=>({q:[0,8,6],qr:[-.05,0,0],tr:[-.22,0,0],o:[1.1,1.1],cab:[-.36,0,0],e:{p:[-176,676,60],d:[-.35,.92,.15],n:[.35,.15,.95],c:.62,f:"aberta",livre:0,peito:.4},d:{p:[176,676,60],d:[.35,.92,.15],n:[-.35,.15,.95],c:.62,f:"aberta",livre:0,peito:.4}}),explica:()=>({q:[-20,-4,0],qr:[0,.1,-.075],tr:[.05,.18,.125],o:[-.1,.35],cab:[.05,.08,.1],d:{p:[156,446,150],d:[.42,.3,.84],n:[-.1,.86,.36],c:.24,f:"apoia",livre:0,peito:.7}}),duas:()=>({q:[0,-3,6],tr:[.07,0,0],o:[.3,.3],cab:[.03,0,.07],e:{p:[-132,436,158],d:[-.18,.35,.9],n:[.55,.55,.3],c:.26,f:"apoia",livre:0,peito:.7},d:{p:[132,436,158],d:[.18,.35,.9],n:[-.55,.55,.3],c:.26,f:"apoia",livre:0,peito:.7}}),ombros:()=>({q:[0,-8,0],tr:[-.05,0,0],o:[1.5,1.5],cab:[-.03,0,.2],e:{p:[-204,452,90],d:[-.55,.35,.7],n:[.2,.8,.45],c:.16,f:"aberta",livre:0,peito:.6},d:{p:[204,452,90],d:[.55,.35,.7],n:[-.2,.8,.45],c:.16,f:"aberta",livre:0,peito:.6}}),pensa:()=>({q:[20,-5,0],qr:[0,0,.08],tr:[.08,-.08,-.13],o:[.2,.5],of:[.3,.4],cab:[.05,.03,.15],d:{p:[40,582,150],d:[-.42,.86,-.1],n:[-.15,.2,-1],c:.1,f:[.3,.92,1,1,0,.6,.35,1],livre:0,cab:1},e:{p:[-4,428,132],d:[.96,.12,.1],n:[.05,-.4,-1],c:.3,f:"solta",livre:0,peito:1}}),cintura:()=>({q:[18,-2,0],qr:[0,0,.08],tr:[-.06,0,-.12],o:[.2,.1],cab:[-.04,0,.06],e:{p:[-116,352,34],d:[.42,-.45,.55],n:[.62,.1,-.6],c:.95,f:"apoia",livre:0,peito:.3},d:{p:[116,352,34],d:[-.42,-.45,.55],n:[-.62,.1,-.6],c:.95,f:"apoia",livre:0,peito:.3}}),recua:()=>({q:[0,-16,-34],qr:[-.1,0,0],tr:[-.2,0,0],o:[1.4,1.4],cab:[-.03,0,0],e:{p:[-98,566,146],d:[-.1,.97,.12],n:[.12,0,1],c:.3,f:"aberta",livre:0,peito:.8},d:{p:[98,566,146],d:[.1,.97,.12],n:[-.12,0,1],c:.3,f:"aberta",livre:0,peito:.8}}),mandona:({lado:i=1}={})=>({tr:[.02,.05*i,0],o:i>0?[0,.3]:[.3,0],[i>0?"d":"e"]:{p:[i*140,600,120],d:[i*.05,1,.1],n:[-i*.2,0,1],c:.22,f:"aponta",livre:0,peito:.7}}),aceno:()=>({q:[-18,-3,0],qr:[0,0,-.06],tr:[-.03,0,.12],o:[-.1,1],cab:[0,0,-.1],d:{p:[180,704,64],d:[.12,1,.05],n:[-.1,0,1],c:.55,f:"aberta",livre:0,peito:.5}}),testa:()=>({q:[-16,-9,0],qr:[0,0,-.05],tr:[.1,0,.1],o:[.7,-.1],cab:[.13,0,-.1],e:{p:[-58,790,112],d:[.86,.45,-.05],n:[.1,-.1,-1],c:.72,f:"reta",livre:0,cab:1}}),chapeu:({lado:i=-1}={})=>({q:[-i*20,-4,0],qr:[0,0,-i*.07],tr:[.04,i*.06,i*.13],o:i<0?[.9,-.1]:[-.1,.9],cab:[.09,0,i*.1],[i<0?"e":"d"]:{p:[i*146,806,74],d:[-i*.72,.45,.05],n:[-i*.15,-.75,-.6],c:.75,f:"pinca",livre:0,cab:1}}),festa:()=>({q:[0,8,4],qr:[-.05,0,0],tr:[-.18,0,0],o:[1.4,1.4],cab:[-.22,0,0],e:{p:[-158,772,40],d:[-.18,1,.05],n:[.2,0,1],c:.68,f:"punho",livre:0,peito:.3},d:{p:[158,772,40],d:[.18,1,.05],n:[-.2,0,1],c:.68,f:"punho",livre:0,peito:.3}}),aponta:({lado:i=1,alvo:t=[600,560,200]}={})=>{let e=[i*92,532,0],n=gt.n(gt.s(t,e)),s=gt.m(e,gt.e(n,232));return{tr:[.02,.12*Math.sign(t[0]),0],o:i>0?[0,.3]:[.3,0],[i>0?"d":"e"]:{p:s,d:n,n:[-i*.35*Math.abs(n[2])-0,-.6,-.55*Math.abs(n[0])+.1],c:.34,f:"aponta",livre:0,peito:.2}}},leva:({lado:i=1,p:t=[120,440,150],d:e,n,f:s="solta",c:r=.3,firme:a=0,peito:o=0}={})=>({[i>0?"d":"e"]:{p:t,d:e||[i*.1,.4,.9],n:n||[-i,0,.1],f:s,c:r,livre:0,firme:a,peito:o}}),senta:()=>({q:[0,-116,-14],qr:[-.04,0,0],tr:[.12,0,0],o:[.1,.1],cab:[.02,0,0],e:{p:[-62,214,132],d:[.3,-.3,.9],n:[-.05,-.95,-.3],c:.55,f:"apoia",livre:0,peito:0},d:{p:[62,214,132],d:[-.3,-.3,.9],n:[.05,-.95,-.3],c:.55,f:"apoia",livre:0,peito:0},pe:{p:[-58,0,112],r:[0,-.16,0]},pd:{p:[58,0,112],r:[0,.16,0]}}),solta:({lado:i=0}={})=>({...i<=0?{e:Es(-1)}:{},...i>=0?{d:Es(1)}:{},o:[0,0]})},Mu=i=>{let t={...i},e=n=>n&&{...n,...n.p?{p:typeof n.p=="function"?s=>{let r=n.p(s);return[-r[0],r[1],r[2]]}:[-n.p[0],n.p[1],n.p[2]]}:{},...n.d?{d:[-n.d[0],n.d[1],n.d[2]]}:{},...n.n?{n:[-n.n[0],n.n[1],n.n[2]]}:{}};return t.e=e(i.d),t.d=e(i.e),t.e||delete t.e,t.d||delete t.d,i.q&&(t.q=[-i.q[0],i.q[1],i.q[2]]),["qr","tr","cab"].forEach(n=>{i[n]&&(t[n]=[i[n][0],-i[n][1],-i[n][2]])}),["o","of"].forEach(n=>{i[n]&&(t[n]=[i[n][1],i[n][0]])}),t};function Mr(i){if(typeof i=="string"){let e={};return i.split(" ").forEach(n=>{let s=n[0]==="-";if(s&&(n=n.slice(1)),Rs[n])Object.assign(e,s?Mu(Rs[n]()):Rs[n]());else if(vr[n])Object.assign(e,vr[n]);else throw Error("gesto desconhecido: "+n)}),e}if(Array.isArray(i))return i.reduce((e,n)=>Lo(e,Mr(n)),{});let t={};if(i.g){let e=Rs[i.g](i);i.esp&&(e=Mu(e)),t=e}if(i.olha){let[e,n,s=560]=i.olha,r=Math.atan2(e,s),a=-Math.atan2(n-735,Math.hypot(e,s));t.cab=[Ht(a*.62,-.5,.5),Ht(r*.66,-1.2,1.2),i.tomba||0],t.olhar=[Ht(r*.7,-1,1),Ht(-a*1.05,-1,1)]}return i.cara&&Object.assign(t,vr[i.cara]),Lo(t,i)}var Lo=(i,t)=>{let e={...i};for(let n in t)["g","cara","esp","a","lado","alvo","olha","tomba"].includes(n)||(e[n]=(n==="e"||n==="d"||n==="pe"||n==="pd")&&i[n]&&typeof t[n]=="object"?{...i[n],...t[n]}:t[n]);return e},yu=(i,t,e)=>{let[n]=Cn[t];if(t==="e"||t==="d"){let s=(a,o)=>{for(let c=0;c<o.length;c++)i.push([n+a+c,o[c]])},r=(a,o,c)=>{if(typeof c=="function")for(let l=0;l<o;l++)i.push([n+a+l,h=>c(h)[l]]);else s(a,c)};e.p&&r(0,3,e.p),e.d&&r(3,3,e.d),e.n&&r(6,3,e.n),e.c!==void 0&&s(9,[e.c]),e.f&&s(10,typeof e.f=="string"?Yi[e.f]:e.f),(e.livre!==void 0||e.p)&&s(18,[e.livre||0]),(e.firme!==void 0||e.p)&&s(19,[e.firme||0]),(e.peito!==void 0||e.p)&&s(20,[e.peito||0]),(e.mundo!==void 0||e.p)&&s(21,[e.mundo||0]),(e.cab!==void 0||e.p)&&s(22,[e.cab||0]);return}if(t==="pe"||t==="pd"){e.p&&(typeof e.p=="function"?[0,1,2].forEach(s=>i.push([n+s,r=>e.p(r)[s]])):e.p.forEach((s,r)=>i.push([n+r,s]))),e.r&&e.r.forEach((s,r)=>i.push([n+3+r,s]));return}if(t==="olho"&&typeof e=="number"&&(e=[e,e]),typeof e=="function"){let s=Cn[t][1];if(s===1)i.push([n,e]);else for(let r=0;r<s;r++)i.push([n+r,a=>e(a)[r]]);return}(Array.isArray(e)?e:[e]).forEach((s,r)=>i.push([n+r,s]))},Is=i=>(i=Ht(i),i*i*i*(i*(i*6-15)+10)),bu=Lo(Lo(Mr("parado"),Mr("neutro")),{raiz:[0,0,0],giro:0,olhar:[0,0],pe:{p:[-46,0,0],r:[0,-.24,0]},pd:{p:[46,0,0],r:[0,.24,0]}}),fg={nega:(i,t,e,n)=>{let s=Math.sin(ie*(n||1.75)*t);i.cab[1]+=e*.3*s,i.cab[2]-=e*.05*s,i.tr[1]-=e*.05*s,i.olhar[0]-=e*.35*s},sim:(i,t,e,n)=>{let s=.5-.5*Math.cos(ie*(n||1.7)*t);i.cab[0]+=e*.24*s,i.tr[0]+=e*.03*s,i.olhar[1]+=e*.25*s},treme:(i,t,e,n,s)=>{let r=a=>Pe(s*11,a,2)*e;i.cab[2]+=r(1)*.05,i.cab[1]+=r(2)*.05,i.tr[2]+=r(3)*.02,[i.e,i.d].forEach((a,o)=>{a.p=[a.p[0]+r(5+o*3)*7,a.p[1]+r(6+o*3)*7,a.p[2]]}),i.o[0]+=r(9)*.2,i.o[1]+=r(10)*.2},ri:(i,t,e,n,s)=>{let r=Math.abs(Math.sin(ie*2.3*t));i.o[0]+=e*.5*r,i.o[1]+=e*.5*r,i.cab[0]-=e*.1*r,i.tr[0]+=e*.05*r,i.q[1]-=e*5*r,i.boca[2]+=e*.14*r},pula:(i,t,e,n)=>{let s=n||1.65,r=t*s%1,a=r<.62?Math.sin(le*r/.62):0,o=r>=.62?Math.sin(le*(r-.62)/.38):0;i.raiz[1]+=e*78*a,i.q[1]-=e*30*o,i.tr[0]+=e*.12*o,i.pe.r[0]+=e*.55*a,i.pd.r[0]+=e*.55*a,i.pe.p[2]-=e*20*a,i.pd.p[2]-=e*20*a,i.e.p[1]+=e*(34*a-40*o),i.d.p[1]+=e*(34*a-40*o),i.cab[0]+=e*(.1*o-.08*a)},danca:(i,t,e,n)=>{let s=Math.sin(ie*(n||.9)*t),r=Math.cos(ie*(n||.9)*t);i.q[0]+=e*24*s,i.q[1]-=e*9*Math.abs(r),i.qr[2]+=e*.1*s,i.qr[1]+=e*.12*r,i.tr[2]-=e*.17*s,i.cab[2]+=e*.08*s,i.o[0]+=e*.5*s,i.o[1]-=e*.5*s},acena:(i,t,e,n)=>{let s=Math.sin(ie*(n||2.2)*t),r=Math.sin(ie*(n||2.2)*t-.7);i.d.p=[i.d.p[0]+e*30*s,i.d.p[1]-e*6*Math.abs(s),i.d.p[2]],i.d.d=[i.d.d[0]+e*.48*r,i.d.d[1],i.d.d[2]],i.tr[2]+=e*.03*s},escreve:(i,t,e,n,s)=>{let r=Math.sin(s*13),a=Math.sin(s*19+1),o=s*.8%1;i.d.p=[i.d.p[0]+e*(6*r+26*(o-.5)),i.d.p[1]+e*5*a,i.d.p[2]],i.d.d=[i.d.d[0]+e*.07*r,i.d.d[1],i.d.d[2]]},aperta:(i,t,e,n)=>{let s=Math.sin(ie*(n||2.6)*t);i.d.p=[i.d.p[0],i.d.p[1]+e*16*s,i.d.p[2]],i.o[1]+=e*.25*s,i.tr[2]+=e*.015*s},apertaE:(i,t,e,n)=>{let s=Math.sin(ie*(n||2.6)*t);i.e.p=[i.e.p[0],i.e.p[1]+e*16*s,i.e.p[2]],i.o[0]+=e*.25*s,i.tr[2]-=e*.015*s},sacode:(i,t,e,n)=>{let s=Math.sin(ie*(n||3.1)*t),r=Math.cos(ie*(n||3.1)*t);i.q[2]+=e*27*s,i.q[0]+=e*12*s,i.q[1]-=e*(5+5*r),i.tr[0]-=e*.17*s,i.tr[2]-=e*.05*s,i.cab[0]+=e*.13*r,i.cab[2]+=e*.05*s,i.o[0]+=e*(.4+.4*s),i.o[1]+=e*(.4+.4*s)},soluca:(i,t,e,n,s)=>{let r=Math.pow(Math.abs(Math.sin(ie*.9*t)),3);i.o[0]+=e*.8*r,i.o[1]+=e*.8*r,i.cab[0]-=e*.05*r,i.tr[0]+=e*.03*r},respira:(i,t,e,n)=>{let s=.5-.5*Math.cos(ie*(n||.5)*t);i.ar2=(i.ar2||0)+e*s*2.6,i.o[0]+=e*.9*s,i.o[1]+=e*.9*s,i.cab[0]-=e*.1*s,i.q[1]+=e*5*s}},Mn=60,xr=4,yr=class{constructor(t,e,{sem:n=1,anda:s=null,extra:r=null,calma:a=1,semPisca:o=0,fala:c=null,sola:l=null,vento:h=0,camadas:p=[]}={}){this.camadas=p,this.vento=h,this.viradas=[];let u=null;e.forEach(([U,R,T])=>{let w=Mr(R);typeof w.giro=="number"&&(u!==null&&U>0&&Math.abs(w.giro-u)>.35&&!s&&this.viradas.push([U,(T||.5)+.12]),u=w.giro)});let m=Math.ceil((t+.2)*Mn)+1,g=[];for(let U=0;U<Fe;U++)g.push([]);let x=[];for(let U in bu)yu(x,U,bu[U]);x.forEach(([U,R])=>g[U].push([-99,.01,R])),e.forEach(([U,R,T])=>{let w=Mr(R);w.giro!==void 0&&typeof w.giro=="number"&&!w.cab&&(w.cab=[0,w.giro*.8,0]);let C=[];for(let F in w)Cn[F]&&yu(C,F,w[F]);let D=U<=0?.001:T||.5;U<=0&&(U=-98),C.forEach(([F,G])=>g[F].push([U,Cs[F][0]===15?Math.min(D,.16):(Cs[F][0]===0,D),G]))});let d=this.T=new Float32Array(m*Fe),f=new Float32Array(m*Fe),M=(U,R)=>typeof U=="function"?U(R):U;for(let U=0;U<Fe;U++){let R=g[U],T=Cs[U][3];for(let w=0;w<m;w++){let C=w/Mn-T,D=0,F=!0;for(let[G,N,z]of R){if(C<G-.14)continue;let X=(C-G)/N;if(F){D=M(z,w/Mn),F=!1;continue}let V=Is(X),Q=M(z,w/Mn),k=0;if(X<0&&typeof z!="function"&&U>=4&&U<52&&!(U>=29&&U<43)){let q=Math.sin(le*Ht((C-G+.14)/.14));k=-.045*(Q-D)*q*(N<.9?1:.4)}D=Ft(D,Q,V)+k}f[w*Fe+U]=D}}["e","d"].forEach((U,R)=>{let T=Cn[U][0],w=R?1:-1,C=g[T];for(let D=1;D<C.length;D++){let[F,G,N]=C[D];if(typeof N=="function"||F<-9)continue;let z=Ht(Math.floor((F+.05)*Mn),0,m-1),X=Ht(Math.ceil((F+G+.05)*Mn),0,m-1);if(X<=z+2)continue;let V=[0,1,2].map(et=>f[z*Fe+T+et]),Q=[0,1,2].map(et=>f[X*Fe+T+et]),k=gt.c(gt.s(Q,V));if(k<30)continue;let q=Math.min(k*.2,62);for(let et=z;et<=X;et++){let st=Math.sin(le*Is((et/Mn-F-.05)/G));f[et*Fe+T]+=w*q*.55*st,f[et*Fe+T+2]+=q*.95*st}}});for(let U=0;U<Fe;U++){let[R,T]=Cs[U];if(!R){for(let G=0;G<m;G++)d[G*Fe+U]=f[G*Fe+U];continue}let w=ie*R,C=1/(Mn*xr),D=f[U],F=0;d[U]=D;for(let G=1;G<m;G++){let N=f[(G-1)*Fe+U],z=f[G*Fe+U];for(let X=1;X<=xr;X++){let V=N+(z-N)*X/xr,Q=(z-N)*Mn,k=w*w*(V-D)+2*T*w*(Q*.55-F);F+=k*C,D+=F*C}d[G*Fe+U]=D}}["e","d"].forEach(U=>{let R=Cn[U][0];for(let T=0;T<m;T++){let w=d[T*Fe+R+19];if(w>.001)for(let C=0;C<9;C++)d[T*Fe+R+C]=Ft(d[T*Fe+R+C],f[T*Fe+R+C],w)}});let A=n*7919|0,v=()=>{A=Math.imul(A^A>>>15,1|A)+1831565813|0;let U=Math.imul(A^A>>>7,61|A);return((U^U>>>14)>>>0)/4294967296};this.pis=[];let I=.5+v()*1.6;for(;I<t;)this.pis.push(I),I+=1.7+v()*2.6,v()<.15&&(this.pis.push(I),I+=.28);let S=Cn.olhar[0];for(let U=1;U<g[S].length;U++){let R=g[S][U][0];R>.25&&v()<.7&&this.pis.push(R-.03)}this.pis=this.pis.sort((U,R)=>U-R).filter((U,R,T)=>{if(T.ok||(T.ok=-9),U-T.ok<.95)return!1;for(let[w,,C]of g[Cn.olho[0]])if(typeof C=="number"&&C>1.25&&U>w-.05&&U<w+.9)return!1;return T.ok=U,!0}),this.semPisca=o,this.sac=[];let _=0;for(;_<t+1;)this.sac.push([_,(v()-.5)*.2,(v()-.5)*.13]),_+=.45+v()*1.2;Object.assign(this,{n:m,dur:t,sem:n,anda:s,extra:r,calma:a,fala:c,sola:l});let E=this.Pn=new Float32Array(m*6),H=[[1.55,.26],[1.05,.3],[1.35,.24]],O=[0,1,2,3,4,5].map(()=>[null,0]);for(let U=0;U<m;U++){let R=this.bruto(U/Mn),T=R.raiz[0]/(this.e||1)+R.q[0]*Math.cos(R.giro)+R.q[2]*Math.sin(R.giro),w=(R.raiz[2]||0)+R.q[2]*Math.cos(R.giro)-R.q[0]*Math.sin(R.giro),C=T+(R.tr[2]+R.qr[2])*-190*Math.cos(R.giro)+(R.tr[0]+R.qr[0])*190*Math.sin(R.giro),D=w+(R.tr[0]+R.qr[0])*190*Math.cos(R.giro),F=R.giro+R.qr[1];[[T,H[0]],[w,H[0]],[C,H[1]],[D,H[1]],[F,H[2]],[R.giro+R.tr[1]+R.qr[1],H[1]]].forEach(([G,[N,z]],X)=>{let V=O[X];V[0]===null&&(V[0]=G);let Q=ie*N,k=1/(Mn*xr);for(let q=0;q<xr;q++)V[1]+=(Q*Q*(G-V[0])-2*z*Q*V[1])*k,V[0]+=V[1]*k;E[U*6+X]=V[0]-G})}}canal(t){let e=Ht(t*Mn,0,this.n-1.001),n=e|0,s=e-n,r=this.T;return a=>r[n*Fe+a]+(r[(n+1)*Fe+a]-r[n*Fe+a])*s}bruto(t){let e=this.canal(t),n=o=>{let[c,l]=Cn[o];if(l===1)return e(c);let h=[];for(let p=0;p<l;p++)h.push(e(c+p));return h},s={raiz:n("raiz"),giro:n("giro"),q:n("q"),qr:n("qr"),tr:n("tr"),o:n("o"),of:n("of"),cab:n("cab")},r=o=>{let c=Cn[o][0],l=(h,p)=>{let u=[];for(let m=0;m<p;m++)u.push(e(c+h+m));return u};return{p:l(0,3),d:l(3,3),n:l(6,3),c:e(c+9),f:l(10,8),livre:e(c+18),firme:e(c+19),peito:e(c+20),mundo:e(c+21),cab:e(c+22)}};s.e=r("e"),s.d=r("d");{let o=Math.cos(s.giro),c=Math.sin(s.giro),l=h=>[h[0]*o-h[2]*c,h[1],h[0]*c+h[2]*o];[s.e,s.d].forEach(h=>{if(h.mundo>.001){let p=h.mundo;h.p=gt.l(h.p,l(h.p),p),h.d=gt.l(h.d,l(h.d),p),h.n=gt.l(h.n,l(h.n),p)}})}let a=o=>{let c=Cn[o][0];return{p:[e(c),e(c+1),e(c+2)],r:[e(c+3),e(c+4),e(c+5)]}};s.pe=a("pe"),s.pd=a("pd"),s.olhar=n("olhar"),s.olho=n("olho"),s.pal=n("pal"),s.sob=n("sob"),s.boca=n("boca"),this.anda&&dg(s,this.anda(t),t);for(let[o,c]of this.viradas){let l=(t-o)/c;l>0&&l<1&&(s.pe.p[1]+=20*Math.max(0,Math.sin(ie*l)),s.pd.p[1]+=20*Math.max(0,-Math.sin(ie*l)),s.q[1]-=7*Math.sin(le*l))}for(let o of this.camadas){let[c,l,h,p=1,u=0]=o,m=Nt(l,l+.18,t)*Nt(h,h-.22,t);m>0&&fg[c](s,t-l,m*p,u,t)}return this.extra&&this.extra(s,t),s}em(t){let e=this.bruto(t),n=this.sem*13.7,s=this.calma,r=(v,I)=>Pe(t*v+n+I,n*.7+I*3.1,I),a=.5+.5*Math.sin(t*ie*.27+n);e.ar=a*1.1*s+(e.ar2||0),e.q[0]+=r(.33,1)*9*s,e.q[1]+=(a-.5)*2.4*s,e.qr[2]+=r(.33,1)*.026*s,e.tr[0]+=r(.3,2)*.016*s-a*.012*s,e.tr[1]+=r(.27,3)*.022*s,e.tr[2]+=r(.33,1.4)*-.036*s,e.o[0]+=a*.16*s,e.o[1]+=a*.16*s,e.cab[0]+=r(.42,5)*.026*s,e.cab[1]+=r(.31,6)*.05*s,e.cab[2]+=r(.36,7)*.045*s,[e.e,e.d].forEach((v,I)=>{let S=(1-v.firme)*s;v.p=[v.p[0]+r(.45,10+I*4)*5*S,v.p[1]+r(.4,11+I*4)*5*S+(a-.5)*3*S,v.p[2]+r(.38,12+I*4)*5*S],v.d=[v.d[0]+r(.5,20+I)*.05*S,v.d[1],v.d[2]+r(.5,22+I)*.05*S],v.f=v.f.map((_,E)=>E<4?_+r(.55,30+I*5+E)*.05*S:_)});let o=1;if(!this.semPisca)for(let v of this.pis){let I=t-v;I>-.01&&I<.2&&(o=Math.min(o,I<.055?1-Is((I+.01)/.06):I<.085?0:Is((I-.085)/.11)))}e.pisca=o,e.olho=e.olho.map(v=>v*o),e.sob[0]-=(1-o)*.12;let c=this.sac[0];for(let v of this.sac)v[0]<=t&&(c=v);if(e.olhar=[e.olhar[0]+c[1]*s,e.olhar[1]+c[2]*s],this.fala){let v=0;for(let[I,S]of this.fala)v=Math.max(v,Nt(I-.05,I+.08,t)*Nt(S+.08,S-.05,t));if(v>.01){let I=Math.abs(Math.sin(t*15.3+n))*.6+.4*Math.abs(Pe(t*9,n,3))*1.6,S=Ht(I*.62-.05);e.boca=[Ft(e.boca[0],.92+.22*Pe(t*7,n,1),v),Ft(e.boca[1],e.boca[1]*.7+.1,v),Ft(e.boca[2],S*.62,v),Ft(e.boca[3],Ht(.25+.5*Pe(t*6,n,2)),v),Ft(e.boca[4],.7,v)];let _=(E,H)=>Pe(t*E+n,H,5);e.cab[0]+=v*(.045*Math.sin(t*7.7)+.12*_(1.5,1)),e.cab[1]+=v*.16*_(1.1,2),e.cab[2]+=v*.13*_(1.2,3),e.tr[2]+=v*.07*_(.9,4),e.q[0]+=v*12*_(.8,5),e.o[0]+=v*.7*Math.max(0,_(1.3,6)),e.o[1]+=v*.7*Math.max(0,_(1.3,7)),e.sob[0]+=v*.45*_(2.2,8)}}let l=Ht(t*Mn,0,this.n-1.001),h=l|0,p=l-h,u=v=>this.Pn[h*6+v]+(this.Pn[(h+1)*6+v]-this.Pn[h*6+v])*p,m=Math.cos(e.giro),g=Math.sin(e.giro),x=(v,I)=>I*Math.tanh(v/I),d=u(0),f=u(1),M=u(2),A=u(3);if(e.pano={x:x(d*m-f*g,90)*.8,z:x(d*g+f*m,90)*.8,cx:x(M*m-A*g,150),cz:x(M*g+A*m,150)-4,g:x(u(4),.9),f:t*.55+n},this.vento){let v=typeof this.vento=="function"?this.vento(t):this.vento,I=Math.abs(v),S=v*(62+15*Math.sin(t*5.3+n)+9*Math.sin(t*11.7+n*2));e.pano.x+=S*m,e.pano.z-=S*g,e.pano.cx+=1.9*S*m,e.pano.cz-=1.9*S*g,e.pano.f+=t*2.6*I,e.vento=I*1.5}return e}corpo(t){let e=this.em(t),n=s=>({p:s.p,d:s.d,n:s.n,c:s.c,f:s.f,peito:s.peito,cab:s.cab});return{R:e,pose:{raiz:[0,0,0],giro:e.giro,qp:e.q,qr:e.qr,tr:e.tr,omb:e.o,ombf:e.of,cr:[e.cab[0],Ht(e.cab[1]-e.giro,-1.4,1.4),e.cab[2]],m:[n(e.e),n(e.d)],p:[e.pe,e.pd],rosto:{olhar:e.olhar,olho:e.olho,pal:e.pal,sob:e.sob,boca:e.boca},pano:e.pano,ar:e.ar,vento:e.vento||0}}}};function dg(i,{D:t,k:e=1,L:n=250,alt:s=1,peso:r=0,bal:a=1}){if(e<=.001)return;let o=(t/n%1+1)%1,c=g=>{g=(g%1+1)%1;let x,d=0,f=0;if(g<.6)x=n*(.3-g),f=g<.09?-.34*(1-g/.09):g>.4?.8*Is((g-.4)/.2)*.8:0;else{let M=(g-.6)/.4,A=M*M*(3-2*M);x=n*(-.3+.6*A),d=(30*Math.sin(le*Math.pow(M,.85))+4)*s*Math.sin(le*Ht(M*1.02,0,1))**.4,f=Ft(.64,-.34,Is(M*1.05))}return[x,d,f]},l=c(o),h=c(o+.5),p=Math.cos(ie*o),u=Math.sin(ie*o);i.pe.p=[Ft(i.pe.p[0],-34,e),i.pe.p[1]+l[1]*e,Ft(i.pe.p[2],l[0],e)],i.pe.r=[l[2]*e,Ft(i.pe.r[1],-.08,e),0],i.pd.p=[Ft(i.pd.p[0],34,e),i.pd.p[1]+h[1]*e,Ft(i.pd.p[2],h[0],e)],i.pd.r=[h[2]*e,Ft(i.pd.r[1],.08,e),0],i.q=[i.q[0]*(1-e)+e*-9*Math.sin(ie*(o+.03))*(1+r*.6),i.q[1]-e*(8+9*Math.cos(2*ie*(o-.05)))*(1+r*.4),i.q[2]+e*3*Math.sin(2*ie*o)],i.qr=[i.qr[0]+e*.05,i.qr[1]-e*.17*p,i.qr[2]+e*.055*u],i.tr=[i.tr[0]+e*(.035+.02*Math.cos(2*ie*o+.6)),i.tr[1]+e*.3*Math.cos(ie*(o-.03)),i.tr[2]-e*.075*Math.sin(ie*(o-.03))],i.cab[0]+=e*.022*Math.cos(2*ie*(o-.09)),i.cab[2]+=e*.022*u;let m=(g,x,d)=>{let f=g.livre*e*a,M=d*100,A=302+Math.max(0,d)*62+Math.max(0,-d)*22;g.p=gt.l(g.p,[x*(126-Math.max(0,d)*20),A,18+M],f),g.d=gt.l(g.d,[x*.02-x*Math.max(0,d)*.15,-1+Math.max(0,d)*.62,.12+d*.6],f),g.peito=Ft(g.peito,.25,f)};m(i.e,-1,-Math.cos(ie*(o-.045))),m(i.d,1,Math.cos(ie*(o-.045)))}var br=5200,Tr=Math.PI,ol=i=>Math.pow(Math.max(i,0),2.2),en=null,Do=null,wr,ui,fn,Ar,fi,Ji,Sr=1100,Ps=1960,ll={},Su={};function pg(){if(en)return;let i=document.createElement("canvas");en=new To({canvas:i,alpha:!0,antialias:!0,preserveDrawingBuffer:!0,premultipliedAlpha:!0}),en.setPixelRatio(1),en.setSize(Sr,Ps,!1),en.toneMapping=er,en.toneMappingExposure=1.02,en.shadowMap.enabled=!0,en.shadowMap.type=Gi,en.setScissorTest(!0),en.setClearColor(0,0),Do=vu(),wr=new Vs,ui=new sn(10,1,2500,9e3),ui.matrixAutoUpdate=!0,fn=new zi("#fff",2.5),fn.castShadow=!0,fn.shadow.mapSize.set(1024,1024),fn.shadow.bias=-8e-4,fn.shadow.normalBias=2.2,fn.shadow.radius=3,Ar=new Qs("#fff","#888",1),fi=new zi("#fff",1),Ji=new zi("#fff",1),wr.add(fn,fn.target,Ar,fi,fi.target,Ji,Ji.target)}var mg=i=>ll[i]||(ll[i]=new Io(Ut[i.split("#")[0]],Do));function gg(i,t,e,n){return Su[i]||(Su[i]=new yr(t,typeof e=="function"?e():e,typeof n=="function"?n():n||{}))}function _g(i,t,e,n,{e:s=1,giro:r=1.12,L:a=250,peso:o=0,bal:c=1,alt:l=1}={}){let h=Math.sign(t-i)||1,p=.35,u=.45,m=n-e,g=1/(m-p/2-u/2),x=M=>{let A=Ht(M-e,0,m),v;if(A<p)v=g*A*A/(2*p);else if(A<m-u)v=g*(p/2+A-p);else{let I=m-A;v=1-g*I*I/(2*u)}return v},d=h*r,f=Math.abs(t-i)/s;return{giro:d,raiz:M=>[(i+(t-i)*x(M)-i)/s,0,0],anda:M=>({D:f*x(M)/Math.sin(r),k:Nt(e-.02,e+p,M)*Nt(n+.05,n-u*.8,M),L:a,peso:o,bal:c,alt:l})}}function xg({x:i,y:t,e=1,giro:n=1,raiz:s,pe:r,pd:a}){let o=(c,l)=>{let[,h,p]=c[0],u=0;for(let m=1;m<c.length;m++){let[g,x,d,f=.4,M=0]=c[m],A=Ht((l-g+f)/f);if(A<=0)break;let v=A*A*(3-2*A),I=M?Nt(0,.62,A):v;h=Ft(h,x,v),p=Ft(p,d,I)-M*Math.sin(Tr*A),u=A<1&&M?A:0}return[h,p,u]};return{raiz:c=>{let[l,h]=o(s,c);return[(l-i)/e,(t-h)/e,0]},extra:(c,l)=>{let[h,p]=o(s,l);[[c.pe,r,-1],[c.pd,a,1]].forEach(([u,m,g])=>{let[x,d,f]=o(m,l);u.p=[g*38,(p-d)/e,(x-h)/e/Math.sin(n)],u.r=[f?.75*Math.sin(Tr*Math.min(1,f*1.5))*(f<.66?1:0):0,g*.1,0]})}}}var cl=new J;function vg(i,t,e,{al:n=1,res:s=1,sombraNoFundo:r=0,incl:a=.045,so:o=null}={}){pg();let c=Array.isArray(t)?t:[t],l=c[0],h=i.getTransform(),p=Math.hypot(h.a,h.b),[u,m,g]=[l.x,l.y,l.e||1],x=1e9,d=1e9,f=-1e9,M=-1e9,A=[],v=[],I=Math.cos(a),S=Math.sin(a),_=L=>{let Tt=(L.y-430)*I-L.z*S,Dt=(L.y-430)*S+L.z*I,xt=br/(br-Dt);return[u+L.x*xt*g,m-(430+Tt*xt)*g]};c.forEach(L=>{let Tt=L.e||1,Dt=L.f.corpo(L.t),xt=mg(L.n),ct=Dt.R.raiz,ue=L.x+ct[0]*Tt,Bt=L.y-ct[1]*Tt,Zt=Tt/g*(Ut[L.n.split("#")[0]].esc||1),P=[null,null],y=()=>{xt.pose(Dt.pose),xt.G.scale.setScalar(Zt),xt.G.position.set((ue-u)/g,-(Bt-m)/g,(L.z||0)+(ct[2]||0)),xt.G.rotation.set(0,Dt.pose.giro,L.rot||0,"ZYX")};y(),xt.bra.forEach((ft,K)=>{let it=L.mao&&L.mao[K?"d":"e"];if(Object.values(ft.pr||{}).forEach(rt=>{rt.visible=!1}),!it)return;let[vt,bt]=Array.isArray(it)?it:[it,{}],B=vt+JSON.stringify(bt||{});if(ft.pr=ft.pr||{},!ft.pr[B]){let rt=al[vt](Do,bt||{});rt.traverse(mt=>{mt.isMesh&&(mt.castShadow=mt.receiveShadow=!0)}),bt&&bt.vira&&(rt.scale.x=-1),bt&&bt.gira&&rt.rotation.set(...bt.gira),bt&&bt.poe&&rt.position.set(...bt.poe),bt&&bt.esc&&rt.scale.multiplyScalar(bt.esc),K===1&&(rt.position.x*=-1,rt.rotation.y*=-1,rt.rotation.z*=-1,rt.scale.x*=-1),ft.mao.G.add(rt),ft.pr[B]=rt}let j=ft.pr[B];j.visible=!0,P[K]=j,j.userData.eixo&&bt&&bt.ang&&j.userData.eixo.rotation.set(...bt.ang)});let Y=ft=>{xt.G.updateMatrixWorld(!0);let K=P[ft];return K&&K.userData.ponta?K.localToWorld(cl.set(...K.userData.ponta)):xt.bra[ft].mao.G.localToWorld(cl.set(0,44,16))};if(L.mira)for(let ft=0;ft<3;ft++){let K=0;["e","d"].forEach((it,vt)=>{let bt=L.mira[it];if(!bt)return;let[B,j,rt=1]=bt;if(rt<=0)return;let[mt,St]=_(Y(vt)),At=(B-mt)/g/Zt,qt=-(j-St)/g/Zt,lt=Dt.pose.giro,$t=Dt.pose.m[vt];Dt.pose.m[vt]={...$t,p:[$t.p[0]+At*Math.cos(lt)*rt,$t.p[1]+qt*rt,$t.p[2]+At*Math.sin(lt)*rt]},K=1}),K&&y()}if(xt.voa&&(xt.voa.visible=!1),L.chap){let{m:ft="d",w:K=0,k:it="panama",ang:vt=[1.1,0,0],of:bt=[0,0,0],esc:B=.8}=L.chap,j=xt.voa;if(!j){j=xt.voa=new re;let zt=al[it](Do).userData.eixo.children[0];zt.position.set(0,0,0),zt.castShadow=zt.receiveShadow=!0,j.add(zt),xt.G.add(j)}j.visible=!0,xt.G.updateMatrixWorld(!0);let rt=xt.G.matrixWorld.clone().invert().multiply(xt.cab.G.matrixWorld),mt=new J,St=new Be,At=new J;rt.decompose(mt,St,At),St.multiply(new Be().setFromEuler(new cn(-.07,0,0)));let qt=new Be().setFromEuler(new cn(...vt,"YXZ")),lt=xt.bra[ft==="d"?1:0].palma,$t=new J(0,-92*B,0).applyQuaternion(qt).add(new J(lt[0]+bt[0],lt[1]+bt[1],lt[2]+bt[2]));j.position.lerpVectors(mt,$t,K),j.quaternion.slerpQuaternions(St,qt,K),j.scale.setScalar(Ft(At.x,B,K))}if(L.so){xt.G.children.forEach(K=>{K.userData.v=K.visible,K.visible=!1});let ft=K=>L.so==="maos"||L.so==="bracos"||L.so.endsWith(K?"d":"e");xt.bra.forEach((K,it)=>{ft(it)&&(K.mao.G.visible=!0,L.so.startsWith("braco")&&(K.pele.malha.visible=!0,K.manga&&(K.manga.malha.visible=!0),K.punho&&(K.punho.malha.visible=!0)))}),xt.escondido=1}wr.add(xt.G),A.push(xt);let ht=(L.larg||360)*Tt,at=(L.altura||1090)*Tt;x=Math.min(x,ue-ht),f=Math.max(f,ue+ht),d=Math.min(d,Bt-at),M=Math.max(M,Bt+(L.abaixo||70)*Tt),L.caixa&&([x,d,f,M]=L.caixa),xt.G.updateMatrixWorld(!0);let yt=ft=>_(xt.G.localToWorld(cl.set(...ft)));v.push({X:ue,Y:Bt,R:Dt.R,mao:{e:yt(xt.bra[0].palma),d:yt(xt.bra[1].palma)},ponta:{e:P[0]?_(Y(0)):null,d:P[1]?_(Y(1)):null},cab:yt(xt.centroCab),loc:yt,corpo:xt})});let E=(L,Tt)=>[h.a*L+h.c*Tt+h.e,h.b*L+h.d*Tt+h.f],[H,O]=E(x,d),[U,R]=E(f,M),T=i.canvas.width,w=i.canvas.height,C=Math.max(0,Math.floor(Math.min(H,U))),D=Math.max(0,Math.floor(Math.min(O,R))),F=Math.min(T,Math.ceil(Math.max(H,U))),G=Math.min(w,Math.ceil(Math.max(O,R))),N=F-C,z=G-D,X=()=>A.forEach(L=>{wr.remove(L.G),L.escondido&&(L.G.children.forEach(Tt=>{Tt.visible=Tt.userData.v}),L.escondido=0)});if(N<4||z<4)return X(),v;(N>Sr||z>Ps)&&(Sr=Math.max(Sr,N),Ps=Math.max(Ps,z),en.setSize(Sr,Ps,!1));let[V,Q]=E(u,m),k=g*p,q=430,et=2500,st=et/br,nt=(C-V)/k*st,ut=(F-V)/k*st,_t=((Q-D)/k-q)*st,ot=((Q-G)/k-q)*st;ui.position.set(0,q+Math.sin(a)*br,Math.cos(a)*br),ui.rotation.set(-a,0,0),ui.updateMatrixWorld(),ui.projectionMatrix.makePerspective(nt,ut,_t,ot,et,9e3),ui.projectionMatrixInverse.copy(ui.projectionMatrix).invert();let Mt=e.amb,Rt=e.sol[1],pt=e.sol[0],wt=Mt.map(ol),Ot=Mt.map((L,Tt)=>ol(L+Rt[Tt]*.96)),se=c.map(L=>(L.x-u)/g),Wt=c.map(L=>-(L.y-m)/g),be=(Math.min(...se)+Math.max(...se))/2,Me=Math.min(...Wt),ge=430+Me/2;Ar.color.setRGB(...wt.map(L=>L*1.12),Fn),Ar.groundColor.setRGB(wt[0]*.62,wt[1]*.52,wt[2]*.46,Fn),Ar.intensity=Tr,fn.color.setRGB(...Ot.map((L,Tt)=>Math.max(0,L-wt[Tt])),Fn),fn.intensity=Tr*1.12;let Te=Math.hypot(...pt);fn.position.set(be+pt[0]/Te*1500,470-pt[1]/Te*1500,Math.max(pt[2]/Te,.35)*1500),fn.target.position.set(be,430,0);let Yt=430+(Math.max(...se)-Math.min(...se))/2+(c.length>1?80:0);Object.assign(fn.shadow.camera,{left:-Yt,right:Yt,top:640,bottom:-640+Me,near:200,far:3e3}),fn.shadow.camera.updateProjectionMatrix();{let L=Ot[0]*.3+Ot[1]*.5+Ot[2]*.2;Ji.color.setRGB(...[1.16,.98,.8].map((Tt,Dt)=>Ft(Ot[Dt],L*Tt,.75)),Fn)}if(Ji.intensity=Tr*(e.frente??.23),Ji.position.set(be+60,520,1600),Ji.target.position.set(be,520,0),e.contra){let[L,Tt,Dt]=e.contra,xt=Math.hypot(...L)||1;fi.visible=!0,fi.color.setRGB(...Tt.map(ol),Fn),fi.intensity=1.45*Dt,fi.position.set(be+L[0]/xt*900,430-L[1]/xt*900,-620),fi.target.position.set(be,430,0)}else fi.visible=!1;return en.setViewport(0,0,N,z),en.setScissor(0,0,N,z),en.clear(),en.render(wr,ui),X(),i.save(),i.setTransform(1,0,0,1,0,0),i.globalAlpha*=n,r&&(i.shadowColor=`rgba(10,4,4,${.4*r})`,i.shadowBlur=34*p,i.shadowOffsetX=16*p,i.shadowOffsetY=20*p),i.drawImage(en.domElement,0,Ps-z,N,z,C,D,N,z),i.restore(),v}window.ELENCO3D=hl;})();
