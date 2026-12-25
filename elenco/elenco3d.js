(()=>{var Ru=Object.defineProperty;var Iu=(i,t)=>{for(var e in t)Ru(i,e,{get:t[e],enumerable:!0})};var hl={};Iu(hl,{ELENCO:()=>Dt,FORMA:()=>Zi,Filme:()=>yr,GESTO:()=>Rs,ROSTO:()=>vr,caminha:()=>_g,corpos:()=>ll,desenha:()=>vg,filme:()=>gg,sobe:()=>xg});/**
 * @license
 * Copyright 2010-2026 Three.js Authors
 * SPDX-License-Identifier: MIT
 */var Zl=0,dc=1,Jl=2;var Gi=1,$l=2,Ms=3,On=0,Je=1,hn=2,ki=0,ys=1,pc=2,mc=3,gc=4,Kl=5;var Vi=100,Ql=101,jl=102,th=103,eh=104,nh=200,ih=201,sh=202,rh=203,_c=204,xc=205,ah=206,oh=207,ch=208,lh=209,hh=210,uh=211,fh=212,dh=213,ph=214,na=0,ia=1,sa=2,us=3,ra=4,aa=5,oa=6,ca=7,vc=0,mh=1,gh=2,Jn=0,Mc=1,yc=2,bc=3,Sc=4,Tc=5,wc=6,er=7;var Ac=300,ci=301,Ai=302,nr=303,ir=304,xi=1e3,bn=1001,la=1002,Ne=1003,Da=1004;var Ec=1005;var Ve=1006,_h=1007;var li=1008;var un=1009,Cc=1010,Rc=1011,bs=1012,Na=1013,Bn=1014,An=1015,zn=1016,Ua=1017,Fa=1018,Hi=1020,Ic=35902,Pc=35899,Lc=1021,Dc=1022,Gn=1023,Xn=1026,$n=1027,Nc=1028,Oa=1029,Ei=1030,Ba=1031;var za=1033,sr=33776,rr=33777,ar=33778,or=33779,Ga=35840,ka=35841,Va=35842,Ha=35843,Wa=36196,qa=37492,Xa=37496,Ya=37488,Za=37489,cr=37490,Ja=37491,$a=37808,Ka=37809,Qa=37810,ja=37811,to=37812,eo=37813,no=37814,io=37815,so=37816,ro=37817,ao=37818,oo=37819,co=37820,lo=37821,ho=36492,uo=36494,fo=36495,po=36283,mo=36284,lr=36285,go=36286;var Os=2300,ha=2301,ta=2302,ac=2303,oc=2400,cc=2401,lc=2402;var xh=3200;var _o=0,vh=1,hi="",gn="srgb",Fn="srgb-linear",Bs="linear",we="srgb";var ea=7680;var Mh=519,yh=512,bh=513,Sh=514,Uc=515,Th=516,wh=517,Fc=518,Oc=519,Ah=35044;var Bc="300 es",Sn=2e3,fs=2001;function Pu(i){for(let t=i.length-1;t>=0;--t)if(i[t]>=65535)return!0;return!1}var Lu={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(Lu.Float16Array=Float16Array);function Du(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function zs(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function Eh(){let i=zs("canvas");return i.style.display="block",i}var bl={},ds=null;function zc(...i){let t="THREE."+i.shift();ds?ds("log",t,...i):console.log(t,...i)}function Ch(i){let t=i[0];if(typeof t=="string"&&t.startsWith("TSL:")){let e=i[1];e&&e.isStackTrace?i[0]+=" "+e.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function ee(...i){i=Ch(i);let t="THREE."+i.shift();if(ds)ds("warn",t,...i);else{let e=i[0];e&&e.isStackTrace?console.warn(e.getError(t)):console.warn(t,...i)}}function Qt(...i){i=Ch(i);let t="THREE."+i.shift();if(ds)ds("error",t,...i);else{let e=i[0];e&&e.isStackTrace?console.error(e.getError(t)):console.error(t,...i)}}function Tn(...i){let t=i.join(" ");t in bl||(bl[t]=!0,ee(...i))}function Rh(i,t,e){return new Promise(function(n,s){function r(){switch(i.clientWaitSync(t,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:s();break;case i.TIMEOUT_EXPIRED:setTimeout(r,e);break;default:n()}}setTimeout(r,e)})}var Ih={[na]:na,[sa]:oa,[ra]:ra,[us]:aa,[ia]:ia,[oa]:sa,[ca]:ca,[aa]:us},Yn=class{addEventListener(t,e){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[t]===void 0&&(n[t]=[]),n[t].indexOf(e)===-1&&n[t].push(e)}hasEventListener(t,e){let n=this._listeners;return n===void 0?!1:n[t]!==void 0&&n[t].indexOf(e)!==-1}removeEventListener(t,e){let n=this._listeners;if(n===void 0)return;let s=n[t];if(s!==void 0){let r=s.indexOf(e);r!==-1&&s.splice(r,1)}}dispatchEvent(t){let e=this._listeners;if(e===void 0)return;let n=e[t.type];if(n!==void 0){t.target=this;let s=n.slice(0);for(let r=0,a=s.length;r<a;r++)s[r].call(this,t);t.target=null}}},Qe=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"];var Fo=Math.PI/180,ua=180/Math.PI;function hr(){let i=Math.random()*4294967295|0,t=Math.random()*4294967295|0,e=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(Qe[i&255]+Qe[i>>8&255]+Qe[i>>16&255]+Qe[i>>24&255]+"-"+Qe[t&255]+Qe[t>>8&255]+"-"+Qe[t>>16&15|64]+Qe[t>>24&255]+"-"+Qe[e&63|128]+Qe[e>>8&255]+"-"+Qe[e>>16&255]+Qe[e>>24&255]+Qe[n&255]+Qe[n>>8&255]+Qe[n>>16&255]+Qe[n>>24&255]).toLowerCase()}function _e(i,t,e){return Math.max(t,Math.min(e,i))}function Nu(i,t){return(i%t+t)%t}function Oo(i,t,e){return(1-e)*i+e*t}function xo(i){return Math.pow(2,Math.floor(Math.log2(i)))}function Gc(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function Uu(i,t){if(t.constructor===Float32Array||typeof Float16Array<"u"&&t.constructor===Float16Array)return i;let e=Gc(t);if(e===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/e,-1)}function Fu(i,t){if(t.constructor===Float32Array||typeof Float16Array<"u"&&t.constructor===Float16Array)return i;let e=Gc(t);if(e===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*e)}var fe=class{static{this.prototype.isVector2=!0}constructor(t=0,e=0){this.x=t,this.y=e}get width(){return this.x}set width(t){this.x=t}get height(){return this.y}set height(t){this.y=t}set(t,e){return this.x=t,this.y=e,this}setScalar(t){return this.x=t,this.y=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;default:throw new Error("THREE.Vector2: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y)}copy(t){return this.x=t.x,this.y=t.y,this}add(t){return this.x+=t.x,this.y+=t.y,this}addScalar(t){return this.x+=t,this.y+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this}subScalar(t){return this.x-=t,this.y-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this}multiply(t){return this.x*=t.x,this.y*=t.y,this}multiplyScalar(t){return this.x*=t,this.y*=t,this}divide(t){return this.x/=t.x,this.y/=t.y,this}divideScalar(t){return this.multiplyScalar(1/t)}applyMatrix3(t){let e=this.x,n=this.y,s=t.elements;return this.x=s[0]*e+s[3]*n+s[6],this.y=s[1]*e+s[4]*n+s[7],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this}clamp(t,e){return this.x=_e(this.x,t.x,e.x),this.y=_e(this.y,t.y,e.y),this}clampScalar(t,e){return this.x=_e(this.x,t,e),this.y=_e(this.y,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(_e(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(t){return this.x*t.x+this.y*t.y}cross(t){return this.x*t.y-this.y*t.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(_e(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y;return e*e+n*n}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this}equals(t){return t.x===this.x&&t.y===this.y}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this}rotateAround(t,e){let n=Math.cos(e),s=Math.sin(e),r=this.x-t.x,a=this.y-t.y;return this.x=r*n-a*s+t.x,this.y=r*s+a*n+t.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},Be=class{constructor(t=0,e=0,n=0,s=1){this.isQuaternion=!0,this._x=t,this._y=e,this._z=n,this._w=s}static slerpFlat(t,e,n,s,r,a,o){let c=n[s+0],l=n[s+1],h=n[s+2],d=n[s+3],u=r[a+0],m=r[a+1],g=r[a+2],x=r[a+3];if(d!==x||c!==u||l!==m||h!==g){let p=c*u+l*m+h*g+d*x;p<0&&(u=-u,m=-m,g=-g,x=-x,p=-p);let f=1-o;if(p<.9995){let M=Math.acos(p),A=Math.sin(M);f=Math.sin(f*M)/A,o=Math.sin(o*M)/A,c=c*f+u*o,l=l*f+m*o,h=h*f+g*o,d=d*f+x*o}else{c=c*f+u*o,l=l*f+m*o,h=h*f+g*o,d=d*f+x*o;let M=1/Math.sqrt(c*c+l*l+h*h+d*d);c*=M,l*=M,h*=M,d*=M}}t[e]=c,t[e+1]=l,t[e+2]=h,t[e+3]=d}static multiplyQuaternionsFlat(t,e,n,s,r,a){let o=n[s],c=n[s+1],l=n[s+2],h=n[s+3],d=r[a],u=r[a+1],m=r[a+2],g=r[a+3];return t[e]=o*g+h*d+c*m-l*u,t[e+1]=c*g+h*u+l*d-o*m,t[e+2]=l*g+h*m+o*u-c*d,t[e+3]=h*g-o*d-c*u-l*m,t}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get w(){return this._w}set w(t){this._w=t,this._onChangeCallback()}set(t,e,n,s){return this._x=t,this._y=e,this._z=n,this._w=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(t){return this._x=t.x,this._y=t.y,this._z=t.z,this._w=t.w,this._onChangeCallback(),this}setFromEuler(t,e=!0){let n=t._x,s=t._y,r=t._z,a=t._order,o=Math.cos,c=Math.sin,l=o(n/2),h=o(s/2),d=o(r/2),u=c(n/2),m=c(s/2),g=c(r/2);switch(a){case"XYZ":this._x=u*h*d+l*m*g,this._y=l*m*d-u*h*g,this._z=l*h*g+u*m*d,this._w=l*h*d-u*m*g;break;case"YXZ":this._x=u*h*d+l*m*g,this._y=l*m*d-u*h*g,this._z=l*h*g-u*m*d,this._w=l*h*d+u*m*g;break;case"ZXY":this._x=u*h*d-l*m*g,this._y=l*m*d+u*h*g,this._z=l*h*g+u*m*d,this._w=l*h*d-u*m*g;break;case"ZYX":this._x=u*h*d-l*m*g,this._y=l*m*d+u*h*g,this._z=l*h*g-u*m*d,this._w=l*h*d+u*m*g;break;case"YZX":this._x=u*h*d+l*m*g,this._y=l*m*d+u*h*g,this._z=l*h*g-u*m*d,this._w=l*h*d-u*m*g;break;case"XZY":this._x=u*h*d-l*m*g,this._y=l*m*d-u*h*g,this._z=l*h*g+u*m*d,this._w=l*h*d+u*m*g;break;default:ee("Quaternion: .setFromEuler() encountered an unknown order: "+a)}return e===!0&&this._onChangeCallback(),this}setFromAxisAngle(t,e){let n=e/2,s=Math.sin(n);return this._x=t.x*s,this._y=t.y*s,this._z=t.z*s,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(t){let e=t.elements,n=e[0],s=e[4],r=e[8],a=e[1],o=e[5],c=e[9],l=e[2],h=e[6],d=e[10],u=n+o+d;if(u>0){let m=.5/Math.sqrt(u+1);this._w=.25/m,this._x=(h-c)*m,this._y=(r-l)*m,this._z=(a-s)*m}else if(n>o&&n>d){let m=2*Math.sqrt(1+n-o-d);this._w=(h-c)/m,this._x=.25*m,this._y=(s+a)/m,this._z=(r+l)/m}else if(o>d){let m=2*Math.sqrt(1+o-n-d);this._w=(r-l)/m,this._x=(s+a)/m,this._y=.25*m,this._z=(c+h)/m}else{let m=2*Math.sqrt(1+d-n-o);this._w=(a-s)/m,this._x=(r+l)/m,this._y=(c+h)/m,this._z=.25*m}return this._onChangeCallback(),this}setFromUnitVectors(t,e){let n=t.dot(e)+1;return n<1e-8?(n=0,Math.abs(t.x)>Math.abs(t.z)?(this._x=-t.y,this._y=t.x,this._z=0,this._w=n):(this._x=0,this._y=-t.z,this._z=t.y,this._w=n)):(this._x=t.y*e.z-t.z*e.y,this._y=t.z*e.x-t.x*e.z,this._z=t.x*e.y-t.y*e.x,this._w=n),this.normalize()}angleTo(t){return 2*Math.acos(Math.abs(_e(this.dot(t),-1,1)))}rotateTowards(t,e){let n=this.angleTo(t);if(n===0)return this;let s=Math.min(1,e/n);return this.slerp(t,s),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(t){return this._x*t._x+this._y*t._y+this._z*t._z+this._w*t._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let t=this.length();return t===0?(this._x=0,this._y=0,this._z=0,this._w=1):(t=1/t,this._x=this._x*t,this._y=this._y*t,this._z=this._z*t,this._w=this._w*t),this._onChangeCallback(),this}multiply(t){return this.multiplyQuaternions(this,t)}premultiply(t){return this.multiplyQuaternions(t,this)}multiplyQuaternions(t,e){let n=t._x,s=t._y,r=t._z,a=t._w,o=e._x,c=e._y,l=e._z,h=e._w;return this._x=n*h+a*o+s*l-r*c,this._y=s*h+a*c+r*o-n*l,this._z=r*h+a*l+n*c-s*o,this._w=a*h-n*o-s*c-r*l,this._onChangeCallback(),this}slerp(t,e){let n=t._x,s=t._y,r=t._z,a=t._w,o=this.dot(t);o<0&&(n=-n,s=-s,r=-r,a=-a,o=-o);let c=1-e;if(o<.9995){let l=Math.acos(o),h=Math.sin(l);c=Math.sin(c*l)/h,e=Math.sin(e*l)/h,this._x=this._x*c+n*e,this._y=this._y*c+s*e,this._z=this._z*c+r*e,this._w=this._w*c+a*e,this._onChangeCallback()}else this._x=this._x*c+n*e,this._y=this._y*c+s*e,this._z=this._z*c+r*e,this._w=this._w*c+a*e,this.normalize();return this}slerpQuaternions(t,e,n){return this.copy(t).slerp(e,n)}random(){let t=2*Math.PI*Math.random(),e=2*Math.PI*Math.random(),n=Math.random(),s=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(s*Math.sin(t),s*Math.cos(t),r*Math.sin(e),r*Math.cos(e))}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._w===this._w}fromArray(t,e=0){return this._x=t[e],this._y=t[e+1],this._z=t[e+2],this._w=t[e+3],this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._w,t}fromBufferAttribute(t,e){return this._x=t.getX(e),this._y=t.getY(e),this._z=t.getZ(e),this._w=t.getW(e),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},J=class{static{this.prototype.isVector3=!0}constructor(t=0,e=0,n=0){this.x=t,this.y=e,this.z=n}set(t,e,n){return n===void 0&&(n=this.z),this.x=t,this.y=e,this.z=n,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;default:throw new Error("THREE.Vector3: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this}multiplyVectors(t,e){return this.x=t.x*e.x,this.y=t.y*e.y,this.z=t.z*e.z,this}applyEuler(t){return this.applyQuaternion(Sl.setFromEuler(t))}applyAxisAngle(t,e){return this.applyQuaternion(Sl.setFromAxisAngle(t,e))}applyMatrix3(t){let e=this.x,n=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[3]*n+r[6]*s,this.y=r[1]*e+r[4]*n+r[7]*s,this.z=r[2]*e+r[5]*n+r[8]*s,this}applyNormalMatrix(t){return this.applyMatrix3(t).normalize()}applyMatrix4(t){let e=this.x,n=this.y,s=this.z,r=t.elements,a=1/(r[3]*e+r[7]*n+r[11]*s+r[15]);return this.x=(r[0]*e+r[4]*n+r[8]*s+r[12])*a,this.y=(r[1]*e+r[5]*n+r[9]*s+r[13])*a,this.z=(r[2]*e+r[6]*n+r[10]*s+r[14])*a,this}applyQuaternion(t){let e=this.x,n=this.y,s=this.z,r=t.x,a=t.y,o=t.z,c=t.w,l=2*(a*s-o*n),h=2*(o*e-r*s),d=2*(r*n-a*e);return this.x=e+c*l+a*d-o*h,this.y=n+c*h+o*l-r*d,this.z=s+c*d+r*h-a*l,this}project(t){return this.applyMatrix4(t.matrixWorldInverse).applyMatrix4(t.projectionMatrix)}unproject(t){return this.applyMatrix4(t.projectionMatrixInverse).applyMatrix4(t.matrixWorld)}transformDirection(t){let e=this.x,n=this.y,s=this.z,r=t.elements;return this.x=r[0]*e+r[4]*n+r[8]*s,this.y=r[1]*e+r[5]*n+r[9]*s,this.z=r[2]*e+r[6]*n+r[10]*s,this.normalize()}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this}divideScalar(t){return this.multiplyScalar(1/t)}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this}clamp(t,e){return this.x=_e(this.x,t.x,e.x),this.y=_e(this.y,t.y,e.y),this.z=_e(this.z,t.z,e.z),this}clampScalar(t,e){return this.x=_e(this.x,t,e),this.y=_e(this.y,t,e),this.z=_e(this.z,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(_e(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this}cross(t){return this.crossVectors(this,t)}crossVectors(t,e){let n=t.x,s=t.y,r=t.z,a=e.x,o=e.y,c=e.z;return this.x=s*c-r*o,this.y=r*a-n*c,this.z=n*o-s*a,this}projectOnVector(t){let e=t.lengthSq();if(e===0)return this.set(0,0,0);let n=t.dot(this)/e;return this.copy(t).multiplyScalar(n)}projectOnPlane(t){return Bo.copy(this).projectOnVector(t),this.sub(Bo)}reflect(t){return this.sub(Bo.copy(t).multiplyScalar(2*this.dot(t)))}angleTo(t){let e=Math.sqrt(this.lengthSq()*t.lengthSq());if(e===0)return Math.PI/2;let n=this.dot(t)/e;return Math.acos(_e(n,-1,1))}distanceTo(t){return Math.sqrt(this.distanceToSquared(t))}distanceToSquared(t){let e=this.x-t.x,n=this.y-t.y,s=this.z-t.z;return e*e+n*n+s*s}manhattanDistanceTo(t){return Math.abs(this.x-t.x)+Math.abs(this.y-t.y)+Math.abs(this.z-t.z)}setFromSpherical(t){return this.setFromSphericalCoords(t.radius,t.phi,t.theta)}setFromSphericalCoords(t,e,n){let s=Math.sin(e)*t;return this.x=s*Math.sin(n),this.y=Math.cos(e)*t,this.z=s*Math.cos(n),this}setFromCylindrical(t){return this.setFromCylindricalCoords(t.radius,t.theta,t.y)}setFromCylindricalCoords(t,e,n){return this.x=t*Math.sin(e),this.y=n,this.z=t*Math.cos(e),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this}setFromMatrixScale(t){let e=this.setFromMatrixColumn(t,0).length(),n=this.setFromMatrixColumn(t,1).length(),s=this.setFromMatrixColumn(t,2).length();return this.x=e,this.y=n,this.z=s,this}setFromMatrixColumn(t,e){return this.fromArray(t.elements,e*4)}setFromMatrix3Column(t,e){return this.fromArray(t.elements,e*3)}setFromEuler(t){return this.x=t._x,this.y=t._y,this.z=t._z,this}setFromColor(t){return this.x=t.r,this.y=t.g,this.z=t.b,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let t=Math.random()*Math.PI*2,e=Math.random()*2-1,n=Math.sqrt(1-e*e);return this.x=n*Math.cos(t),this.y=e,this.z=n*Math.sin(t),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},Bo=new J,Sl=new Be,ie=class{static{this.prototype.isMatrix3=!0}constructor(t,e,n,s,r,a,o,c,l){this.elements=[1,0,0,0,1,0,0,0,1],t!==void 0&&this.set(t,e,n,s,r,a,o,c,l)}set(t,e,n,s,r,a,o,c,l){let h=this.elements;return h[0]=t,h[1]=s,h[2]=o,h[3]=e,h[4]=r,h[5]=c,h[6]=n,h[7]=a,h[8]=l,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],this}extractBasis(t,e,n){return t.setFromMatrix3Column(this,0),e.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(t){let e=t.elements;return this.set(e[0],e[4],e[8],e[1],e[5],e[9],e[2],e[6],e[10]),this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,s=e.elements,r=this.elements,a=n[0],o=n[3],c=n[6],l=n[1],h=n[4],d=n[7],u=n[2],m=n[5],g=n[8],x=s[0],p=s[3],f=s[6],M=s[1],A=s[4],y=s[7],C=s[2],T=s[5],_=s[8];return r[0]=a*x+o*M+c*C,r[3]=a*p+o*A+c*T,r[6]=a*f+o*y+c*_,r[1]=l*x+h*M+d*C,r[4]=l*p+h*A+d*T,r[7]=l*f+h*y+d*_,r[2]=u*x+m*M+g*C,r[5]=u*p+m*A+g*T,r[8]=u*f+m*y+g*_,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[3]*=t,e[6]*=t,e[1]*=t,e[4]*=t,e[7]*=t,e[2]*=t,e[5]*=t,e[8]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8];return e*a*h-e*o*l-n*r*h+n*o*c+s*r*l-s*a*c}invert(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8],d=h*a-o*l,u=o*c-h*r,m=l*r-a*c,g=e*d+n*u+s*m;if(g===0)return this.set(0,0,0,0,0,0,0,0,0);let x=1/g;return t[0]=d*x,t[1]=(s*l-h*n)*x,t[2]=(o*n-s*a)*x,t[3]=u*x,t[4]=(h*e-s*c)*x,t[5]=(s*r-o*e)*x,t[6]=m*x,t[7]=(n*c-l*e)*x,t[8]=(a*e-n*r)*x,this}transpose(){let t,e=this.elements;return t=e[1],e[1]=e[3],e[3]=t,t=e[2],e[2]=e[6],e[6]=t,t=e[5],e[5]=e[7],e[7]=t,this}getNormalMatrix(t){return this.setFromMatrix4(t).invert().transpose()}transposeIntoArray(t){let e=this.elements;return t[0]=e[0],t[1]=e[3],t[2]=e[6],t[3]=e[1],t[4]=e[4],t[5]=e[7],t[6]=e[2],t[7]=e[5],t[8]=e[8],this}setUvTransform(t,e,n,s,r,a,o){let c=Math.cos(r),l=Math.sin(r);return this.set(n*c,n*l,-n*(c*a+l*o)+a+t,-s*l,s*c,-s*(-l*a+c*o)+o+e,0,0,1),this}scale(t,e){return Tn("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(zo.makeScale(t,e)),this}rotate(t){return Tn("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(zo.makeRotation(-t)),this}translate(t,e){return Tn("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(zo.makeTranslation(t,e)),this}makeTranslation(t,e){return t.isVector2?this.set(1,0,t.x,0,1,t.y,0,0,1):this.set(1,0,t,0,1,e,0,0,1),this}makeRotation(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,n,e,0,0,0,1),this}makeScale(t,e){return this.set(t,0,0,0,e,0,0,0,1),this}equals(t){let e=this.elements,n=t.elements;for(let s=0;s<9;s++)if(e[s]!==n[s])return!1;return!0}fromArray(t,e=0){for(let n=0;n<9;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t}clone(){return new this.constructor().fromArray(this.elements)}},zo=new ie,Tl=new ie().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),wl=new ie().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function Ou(){let i={enabled:!0,workingColorSpace:Fn,spaces:{},convert:function(s,r,a){return this.enabled===!1||r===a||!r||!a||(this.spaces[r].transfer===we&&(s.r=ri(s.r),s.g=ri(s.g),s.b=ri(s.b)),this.spaces[r].primaries!==this.spaces[a].primaries&&(s.applyMatrix3(this.spaces[r].toXYZ),s.applyMatrix3(this.spaces[a].fromXYZ)),this.spaces[a].transfer===we&&(s.r=hs(s.r),s.g=hs(s.g),s.b=hs(s.b))),s},workingToColorSpace:function(s,r){return this.convert(s,this.workingColorSpace,r)},colorSpaceToWorking:function(s,r){return this.convert(s,r,this.workingColorSpace)},getPrimaries:function(s){return this.spaces[s].primaries},getTransfer:function(s){return s===hi?Bs:this.spaces[s].transfer},getToneMappingMode:function(s){return this.spaces[s].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(s,r=this.workingColorSpace){return s.fromArray(this.spaces[r].luminanceCoefficients)},define:function(s){Object.assign(this.spaces,s)},_getMatrix:function(s,r,a){return s.copy(this.spaces[a].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(s){return this.spaces[s].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(s=this.workingColorSpace){return this.spaces[s].workingColorSpaceConfig.unpackColorSpace}},t=[.64,.33,.3,.6,.15,.06],e=[.2126,.7152,.0722],n=[.3127,.329];return i.define({[Fn]:{primaries:t,whitePoint:n,transfer:Bs,toXYZ:Tl,fromXYZ:wl,luminanceCoefficients:e,workingColorSpaceConfig:{unpackColorSpace:gn},outputColorSpaceConfig:{drawingBufferColorSpace:gn}},[gn]:{primaries:t,whitePoint:n,transfer:we,toXYZ:Tl,fromXYZ:wl,luminanceCoefficients:e,outputColorSpaceConfig:{drawingBufferColorSpace:gn}}}),i}var ve=Ou();function ri(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function hs(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var Ki,fa=class{static getDataURL(t,e="image/png"){if(/^data:/i.test(t.src)||typeof HTMLCanvasElement>"u")return t.src;let n;if(t instanceof HTMLCanvasElement)n=t;else{Ki===void 0&&(Ki=zs("canvas")),Ki.width=t.width,Ki.height=t.height;let s=Ki.getContext("2d");t instanceof ImageData?s.putImageData(t,0,0):s.drawImage(t,0,0,t.width,t.height),n=Ki}return n.toDataURL(e)}static sRGBToLinear(t){if(typeof HTMLImageElement<"u"&&t instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&t instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&t instanceof ImageBitmap){let e=zs("canvas");e.width=t.width,e.height=t.height;let n=e.getContext("2d");n.drawImage(t,0,0,t.width,t.height);let s=n.getImageData(0,0,t.width,t.height),r=s.data;for(let a=0;a<r.length;a++)r[a]=ri(r[a]/255)*255;return n.putImageData(s,0,0),e}else if(t.data){let e=t.data.slice(0);for(let n=0;n<e.length;n++)e instanceof Uint8Array||e instanceof Uint8ClampedArray?e[n]=Math.floor(ri(e[n]/255)*255):e[n]=ri(e[n]);return{data:e,width:t.width,height:t.height}}else return ee("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),t}},Bu=0,ps=class{constructor(t=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:Bu++}),this.uuid=hr(),this.data=t,this.dataReady=!0,this.version=0}getSize(t){let e=this.data;return typeof HTMLVideoElement<"u"&&e instanceof HTMLVideoElement?t.set(e.videoWidth,e.videoHeight,0):typeof VideoFrame<"u"&&e instanceof VideoFrame?t.set(e.displayWidth,e.displayHeight,0):e!==null?t.set(e.width||0,e.height||0,e.depth||0):t.set(0,0,0),t}set needsUpdate(t){t===!0&&this.version++}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.images[this.uuid]!==void 0)return t.images[this.uuid];let n={uuid:this.uuid,url:""},s=this.data;if(s!==null){let r;if(Array.isArray(s)){r=[];for(let a=0,o=s.length;a<o;a++)s[a].isDataTexture?r.push(Go(s[a].image)):r.push(Go(s[a]))}else r=Go(s);n.url=r}return e||(t.images[this.uuid]=n),n}};function Go(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?fa.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(ee("Texture: Unable to serialize Texture."),{})}var zu=0,ko=new J,on=class i extends Yn{constructor(t=i.DEFAULT_IMAGE,e=i.DEFAULT_MAPPING,n=bn,s=bn,r=Ve,a=li,o=Gn,c=un,l=i.DEFAULT_ANISOTROPY,h=hi){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:zu++}),this.uuid=hr(),this.name="",this.source=new ps(t),this.mipmaps=[],this.mapping=e,this.channel=0,this.wrapS=n,this.wrapT=s,this.magFilter=r,this.minFilter=a,this.anisotropy=l,this.format=o,this.internalFormat=null,this.type=c,this.offset=new fe(0,0),this.repeat=new fe(1,1),this.center=new fe(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new ie,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=h,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(t&&t.depth&&t.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(ko).x}get height(){return this.source.getSize(ko).y}get depth(){return this.source.getSize(ko).z}get image(){return this.source.data}set image(t){this.source.data=t}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(t){return this.name=t.name,this.source=t.source,this.mipmaps=t.mipmaps.slice(0),this.mapping=t.mapping,this.channel=t.channel,this.wrapS=t.wrapS,this.wrapT=t.wrapT,this.magFilter=t.magFilter,this.minFilter=t.minFilter,this.anisotropy=t.anisotropy,this.format=t.format,this.internalFormat=t.internalFormat,this.type=t.type,this.normalized=t.normalized,this.offset.copy(t.offset),this.repeat.copy(t.repeat),this.center.copy(t.center),this.rotation=t.rotation,this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrix.copy(t.matrix),this.generateMipmaps=t.generateMipmaps,this.mipmapsAutoUpdate=t.mipmapsAutoUpdate,this.premultiplyAlpha=t.premultiplyAlpha,this.flipY=t.flipY,this.unpackAlignment=t.unpackAlignment,this.colorSpace=t.colorSpace,this.renderTarget=t.renderTarget,this.isRenderTargetTexture=t.isRenderTargetTexture,this.isPMREMTexture=t.isPMREMTexture,this.isArrayTexture=t.isArrayTexture,this.userData=JSON.parse(JSON.stringify(t.userData)),this.needsUpdate=!0,this}setValues(t){for(let e in t){let n=t[e];if(n===void 0){ee(`Texture.setValues(): parameter '${e}' has value of undefined.`);continue}let s=this[e];if(s===void 0){ee(`Texture.setValues(): property '${e}' does not exist.`);continue}s&&n&&s.isVector2&&n.isVector2||s&&n&&s.isVector3&&n.isVector3||s&&n&&s.isMatrix3&&n.isMatrix3?s.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";if(!e&&t.textures[this.uuid]!==void 0)return t.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(t).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),e||(t.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(t){if(this.mapping!==Ac)return t;if(t.applyMatrix3(this.matrix),t.x<0||t.x>1)switch(this.wrapS){case xi:t.x=t.x-Math.floor(t.x);break;case bn:t.x=t.x<0?0:1;break;case la:Math.abs(Math.floor(t.x)%2)===1?t.x=Math.ceil(t.x)-t.x:t.x=t.x-Math.floor(t.x);break}if(t.y<0||t.y>1)switch(this.wrapT){case xi:t.y=t.y-Math.floor(t.y);break;case bn:t.y=t.y<0?0:1;break;case la:Math.abs(Math.floor(t.y)%2)===1?t.y=Math.ceil(t.y)-t.y:t.y=t.y-Math.floor(t.y);break}return this.flipY&&(t.y=1-t.y),t}set needsUpdate(t){t===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(t){t===!0&&this.pmremVersion++}};on.DEFAULT_IMAGE=null;on.DEFAULT_MAPPING=Ac;on.DEFAULT_ANISOTROPY=1;var Re=class{static{this.prototype.isVector4=!0}constructor(t=0,e=0,n=0,s=1){this.x=t,this.y=e,this.z=n,this.w=s}get width(){return this.z}set width(t){this.z=t}get height(){return this.w}set height(t){this.w=t}set(t,e,n,s){return this.x=t,this.y=e,this.z=n,this.w=s,this}setScalar(t){return this.x=t,this.y=t,this.z=t,this.w=t,this}setX(t){return this.x=t,this}setY(t){return this.y=t,this}setZ(t){return this.z=t,this}setW(t){return this.w=t,this}setComponent(t,e){switch(t){case 0:this.x=e;break;case 1:this.y=e;break;case 2:this.z=e;break;case 3:this.w=e;break;default:throw new Error("THREE.Vector4: index is out of range: "+t)}return this}getComponent(t){switch(t){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+t)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(t){return this.x=t.x,this.y=t.y,this.z=t.z,this.w=t.w!==void 0?t.w:1,this}add(t){return this.x+=t.x,this.y+=t.y,this.z+=t.z,this.w+=t.w,this}addScalar(t){return this.x+=t,this.y+=t,this.z+=t,this.w+=t,this}addVectors(t,e){return this.x=t.x+e.x,this.y=t.y+e.y,this.z=t.z+e.z,this.w=t.w+e.w,this}addScaledVector(t,e){return this.x+=t.x*e,this.y+=t.y*e,this.z+=t.z*e,this.w+=t.w*e,this}sub(t){return this.x-=t.x,this.y-=t.y,this.z-=t.z,this.w-=t.w,this}subScalar(t){return this.x-=t,this.y-=t,this.z-=t,this.w-=t,this}subVectors(t,e){return this.x=t.x-e.x,this.y=t.y-e.y,this.z=t.z-e.z,this.w=t.w-e.w,this}multiply(t){return this.x*=t.x,this.y*=t.y,this.z*=t.z,this.w*=t.w,this}multiplyScalar(t){return this.x*=t,this.y*=t,this.z*=t,this.w*=t,this}applyMatrix4(t){let e=this.x,n=this.y,s=this.z,r=this.w,a=t.elements;return this.x=a[0]*e+a[4]*n+a[8]*s+a[12]*r,this.y=a[1]*e+a[5]*n+a[9]*s+a[13]*r,this.z=a[2]*e+a[6]*n+a[10]*s+a[14]*r,this.w=a[3]*e+a[7]*n+a[11]*s+a[15]*r,this}divide(t){return this.x/=t.x,this.y/=t.y,this.z/=t.z,this.w/=t.w,this}divideScalar(t){return this.multiplyScalar(1/t)}setAxisAngleFromQuaternion(t){let e=_e(t.w,-1,1);this.w=2*Math.acos(e);let n=Math.sqrt(1-e*e);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=t.x/n,this.y=t.y/n,this.z=t.z/n),this}setAxisAngleFromRotationMatrix(t){let e,n,s,r,c=t.elements,l=c[0],h=c[4],d=c[8],u=c[1],m=c[5],g=c[9],x=c[2],p=c[6],f=c[10];if(Math.abs(h-u)<.01&&Math.abs(d-x)<.01&&Math.abs(g-p)<.01){if(Math.abs(h+u)<.1&&Math.abs(d+x)<.1&&Math.abs(g+p)<.1&&Math.abs(l+m+f-3)<.1)return this.set(1,0,0,0),this;e=Math.PI;let A=(l+1)/2,y=(m+1)/2,C=(f+1)/2,T=(h+u)/4,_=(d+x)/4,E=(g+p)/4;return A>y&&A>C?A<.01?(n=0,s=.707106781,r=.707106781):(n=Math.sqrt(A),s=T/n,r=_/n):y>C?y<.01?(n=.707106781,s=0,r=.707106781):(s=Math.sqrt(y),n=T/s,r=E/s):C<.01?(n=.707106781,s=.707106781,r=0):(r=Math.sqrt(C),n=_/r,s=E/r),this.set(n,s,r,e),this}let M=Math.sqrt((p-g)*(p-g)+(d-x)*(d-x)+(u-h)*(u-h));return Math.abs(M)<.001&&(M=1),this.x=(p-g)/M,this.y=(d-x)/M,this.z=(u-h)/M,this.w=Math.acos((l+m+f-1)/2),this}setFromMatrixPosition(t){let e=t.elements;return this.x=e[12],this.y=e[13],this.z=e[14],this.w=e[15],this}min(t){return this.x=Math.min(this.x,t.x),this.y=Math.min(this.y,t.y),this.z=Math.min(this.z,t.z),this.w=Math.min(this.w,t.w),this}max(t){return this.x=Math.max(this.x,t.x),this.y=Math.max(this.y,t.y),this.z=Math.max(this.z,t.z),this.w=Math.max(this.w,t.w),this}clamp(t,e){return this.x=_e(this.x,t.x,e.x),this.y=_e(this.y,t.y,e.y),this.z=_e(this.z,t.z,e.z),this.w=_e(this.w,t.w,e.w),this}clampScalar(t,e){return this.x=_e(this.x,t,e),this.y=_e(this.y,t,e),this.z=_e(this.z,t,e),this.w=_e(this.w,t,e),this}clampLength(t,e){let n=this.length();return this.divideScalar(n||1).multiplyScalar(_e(n,t,e))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(t){return this.x*t.x+this.y*t.y+this.z*t.z+this.w*t.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(t){return this.normalize().multiplyScalar(t)}lerp(t,e){return this.x+=(t.x-this.x)*e,this.y+=(t.y-this.y)*e,this.z+=(t.z-this.z)*e,this.w+=(t.w-this.w)*e,this}lerpVectors(t,e,n){return this.x=t.x+(e.x-t.x)*n,this.y=t.y+(e.y-t.y)*n,this.z=t.z+(e.z-t.z)*n,this.w=t.w+(e.w-t.w)*n,this}equals(t){return t.x===this.x&&t.y===this.y&&t.z===this.z&&t.w===this.w}fromArray(t,e=0){return this.x=t[e],this.y=t[e+1],this.z=t[e+2],this.w=t[e+3],this}toArray(t=[],e=0){return t[e]=this.x,t[e+1]=this.y,t[e+2]=this.z,t[e+3]=this.w,t}fromBufferAttribute(t,e){return this.x=t.getX(e),this.y=t.getY(e),this.z=t.getZ(e),this.w=t.getW(e),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},da=class extends Yn{constructor(t=1,e=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Ve,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=t,this.height=e,this.depth=n.depth,this.scissor=new Re(0,0,t,e),this.scissorTest=!1,this.viewport=new Re(0,0,t,e),this.textures=[];let s=n.count;for(let r=0;r<s;r++)this.textures[r]=new on({width:t,height:e,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(t={}){let e={minFilter:Ve,generateMipmaps:!1,flipY:!1,internalFormat:null};t.mapping!==void 0&&(e.mapping=t.mapping),t.wrapS!==void 0&&(e.wrapS=t.wrapS),t.wrapT!==void 0&&(e.wrapT=t.wrapT),t.wrapR!==void 0&&(e.wrapR=t.wrapR),t.magFilter!==void 0&&(e.magFilter=t.magFilter),t.minFilter!==void 0&&(e.minFilter=t.minFilter),t.format!==void 0&&(e.format=t.format),t.type!==void 0&&(e.type=t.type),t.anisotropy!==void 0&&(e.anisotropy=t.anisotropy),t.colorSpace!==void 0&&(e.colorSpace=t.colorSpace),t.flipY!==void 0&&(e.flipY=t.flipY),t.generateMipmaps!==void 0&&(e.generateMipmaps=t.generateMipmaps),t.mipmapsAutoUpdate!==void 0&&(e.mipmapsAutoUpdate=t.mipmapsAutoUpdate),t.internalFormat!==void 0&&(e.internalFormat=t.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(e)}get texture(){return this.textures[0]}set texture(t){this.textures[0]=t}set depthTexture(t){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),t!==null&&t.renderTarget===null&&(t.renderTarget=this),this._depthTexture=t}get depthTexture(){return this._depthTexture}setSize(t,e,n=1){if(this.width!==t||this.height!==e||this.depth!==n){this.width=t,this.height=e,this.depth=n;for(let r=0,a=this.textures.length;r<a;r++){let o=this.textures[r],c=o.images?o.images[0]:o.image;c.width=t,c.height=e,c.depth=n,o.isData3DTexture!==!0&&(o.isArrayTexture=c.depth>1)}let s=this._depthTexture;this.textures.length===0&&s!==null&&s.renderTarget===this&&(s.image.width=t,s.image.height=e,s.image.depth=n),this.dispose()}this.viewport.set(0,0,t,e),this.scissor.set(0,0,t,e)}clone(){return new this.constructor().copy(this)}copy(t){this.width=t.width,this.height=t.height,this.depth=t.depth,this.scissor.copy(t.scissor),this.scissorTest=t.scissorTest,this.viewport.copy(t.viewport),this.textures.length=0;for(let e=0,n=t.textures.length;e<n;e++){this.textures[e]=t.textures[e].clone(),this.textures[e].isRenderTargetTexture=!0,this.textures[e].renderTarget=this;let s=Object.assign({},t.textures[e].image);this.textures[e].source=new ps(s)}if(this.depthBuffer=t.depthBuffer,this.stencilBuffer=t.stencilBuffer,this.resolveColorBuffer=t.resolveColorBuffer,this.resolveDepthBuffer=t.resolveDepthBuffer,this.resolveStencilBuffer=t.resolveStencilBuffer,this.storeMultisampledColorBuffer=t.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=t.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=t.storeMultisampledStencilBuffer,t.depthTexture!==null)if(t.depthTexture.renderTarget===t){let e=t.depthTexture.clone();e.renderTarget=null,this.depthTexture=e}else this.depthTexture=t.depthTexture;else this.depthTexture=null;return this.samples=t.samples,this.multiview=t.multiview,this.useArrayDepthTexture=t.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},_n=class extends da{constructor(t=1,e=1,n={}){super(t,e,n),this.isWebGLRenderTarget=!0}},Gs=class extends on{constructor(t=null,e=1,n=1,s=1){super(null),this.isDataArrayTexture=!0,this.image={data:t,width:e,height:n,depth:s},this.magFilter=Ne,this.minFilter=Ne,this.wrapR=bn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(t){return super.copy(t),this.wrapR=t.wrapR,this}addLayerUpdate(t){this.layerUpdates.add(t)}clearLayerUpdates(){this.layerUpdates.clear()}};var pa=class extends on{constructor(t=null,e=1,n=1,s=1){super(null),this.isData3DTexture=!0,this.image={data:t,width:e,height:n,depth:s},this.magFilter=Ne,this.minFilter=Ne,this.wrapR=bn,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(t){return super.copy(t),this.wrapR=t.wrapR,this}};var Ce=class i{static{this.prototype.isMatrix4=!0}constructor(t,e,n,s,r,a,o,c,l,h,d,u,m,g,x,p){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],t!==void 0&&this.set(t,e,n,s,r,a,o,c,l,h,d,u,m,g,x,p)}set(t,e,n,s,r,a,o,c,l,h,d,u,m,g,x,p){let f=this.elements;return f[0]=t,f[4]=e,f[8]=n,f[12]=s,f[1]=r,f[5]=a,f[9]=o,f[13]=c,f[2]=l,f[6]=h,f[10]=d,f[14]=u,f[3]=m,f[7]=g,f[11]=x,f[15]=p,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(t){let e=this.elements,n=t.elements;return e[0]=n[0],e[1]=n[1],e[2]=n[2],e[3]=n[3],e[4]=n[4],e[5]=n[5],e[6]=n[6],e[7]=n[7],e[8]=n[8],e[9]=n[9],e[10]=n[10],e[11]=n[11],e[12]=n[12],e[13]=n[13],e[14]=n[14],e[15]=n[15],this}copyPosition(t){let e=this.elements,n=t.elements;return e[12]=n[12],e[13]=n[13],e[14]=n[14],this}setFromMatrix3(t){let e=t.elements;return this.set(e[0],e[3],e[6],0,e[1],e[4],e[7],0,e[2],e[5],e[8],0,0,0,0,1),this}extractBasis(t,e,n){return this.determinantAffine()===0?(t.set(1,0,0),e.set(0,1,0),n.set(0,0,1),this):(t.setFromMatrixColumn(this,0),e.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(t,e,n){return this.set(t.x,e.x,n.x,0,t.y,e.y,n.y,0,t.z,e.z,n.z,0,0,0,0,1),this}extractRotation(t){if(t.determinantAffine()===0)return this.identity();let e=this.elements,n=t.elements,s=1/Qi.setFromMatrixColumn(t,0).length(),r=1/Qi.setFromMatrixColumn(t,1).length(),a=1/Qi.setFromMatrixColumn(t,2).length();return e[0]=n[0]*s,e[1]=n[1]*s,e[2]=n[2]*s,e[3]=0,e[4]=n[4]*r,e[5]=n[5]*r,e[6]=n[6]*r,e[7]=0,e[8]=n[8]*a,e[9]=n[9]*a,e[10]=n[10]*a,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromEuler(t){let e=this.elements,n=t.x,s=t.y,r=t.z,a=Math.cos(n),o=Math.sin(n),c=Math.cos(s),l=Math.sin(s),h=Math.cos(r),d=Math.sin(r);if(t.order==="XYZ"){let u=a*h,m=a*d,g=o*h,x=o*d;e[0]=c*h,e[4]=-c*d,e[8]=l,e[1]=m+g*l,e[5]=u-x*l,e[9]=-o*c,e[2]=x-u*l,e[6]=g+m*l,e[10]=a*c}else if(t.order==="YXZ"){let u=c*h,m=c*d,g=l*h,x=l*d;e[0]=u+x*o,e[4]=g*o-m,e[8]=a*l,e[1]=a*d,e[5]=a*h,e[9]=-o,e[2]=m*o-g,e[6]=x+u*o,e[10]=a*c}else if(t.order==="ZXY"){let u=c*h,m=c*d,g=l*h,x=l*d;e[0]=u-x*o,e[4]=-a*d,e[8]=g+m*o,e[1]=m+g*o,e[5]=a*h,e[9]=x-u*o,e[2]=-a*l,e[6]=o,e[10]=a*c}else if(t.order==="ZYX"){let u=a*h,m=a*d,g=o*h,x=o*d;e[0]=c*h,e[4]=g*l-m,e[8]=u*l+x,e[1]=c*d,e[5]=x*l+u,e[9]=m*l-g,e[2]=-l,e[6]=o*c,e[10]=a*c}else if(t.order==="YZX"){let u=a*c,m=a*l,g=o*c,x=o*l;e[0]=c*h,e[4]=x-u*d,e[8]=g*d+m,e[1]=d,e[5]=a*h,e[9]=-o*h,e[2]=-l*h,e[6]=m*d+g,e[10]=u-x*d}else if(t.order==="XZY"){let u=a*c,m=a*l,g=o*c,x=o*l;e[0]=c*h,e[4]=-d,e[8]=l*h,e[1]=u*d+x,e[5]=a*h,e[9]=m*d-g,e[2]=g*d-m,e[6]=o*h,e[10]=x*d+u}return e[3]=0,e[7]=0,e[11]=0,e[12]=0,e[13]=0,e[14]=0,e[15]=1,this}makeRotationFromQuaternion(t){return this.compose(Gu,t,ku)}lookAt(t,e,n){let s=this.elements;return pn.subVectors(t,e),pn.lengthSq()===0&&(pn.z=1),pn.normalize(),pi.crossVectors(n,pn),pi.lengthSq()===0&&(Math.abs(n.z)===1?pn.x+=1e-4:pn.z+=1e-4,pn.normalize(),pi.crossVectors(n,pn)),pi.normalize(),Rr.crossVectors(pn,pi),s[0]=pi.x,s[4]=Rr.x,s[8]=pn.x,s[1]=pi.y,s[5]=Rr.y,s[9]=pn.y,s[2]=pi.z,s[6]=Rr.z,s[10]=pn.z,this}multiply(t){return this.multiplyMatrices(this,t)}premultiply(t){return this.multiplyMatrices(t,this)}multiplyMatrices(t,e){let n=t.elements,s=e.elements,r=this.elements,a=n[0],o=n[4],c=n[8],l=n[12],h=n[1],d=n[5],u=n[9],m=n[13],g=n[2],x=n[6],p=n[10],f=n[14],M=n[3],A=n[7],y=n[11],C=n[15],T=s[0],_=s[4],E=s[8],V=s[12],B=s[1],F=s[5],P=s[9],S=s[13],w=s[2],R=s[6],L=s[10],O=s[14],k=s[3],N=s[7],z=s[11],Y=s[15];return r[0]=a*T+o*B+c*w+l*k,r[4]=a*_+o*F+c*R+l*N,r[8]=a*E+o*P+c*L+l*z,r[12]=a*V+o*S+c*O+l*Y,r[1]=h*T+d*B+u*w+m*k,r[5]=h*_+d*F+u*R+m*N,r[9]=h*E+d*P+u*L+m*z,r[13]=h*V+d*S+u*O+m*Y,r[2]=g*T+x*B+p*w+f*k,r[6]=g*_+x*F+p*R+f*N,r[10]=g*E+x*P+p*L+f*z,r[14]=g*V+x*S+p*O+f*Y,r[3]=M*T+A*B+y*w+C*k,r[7]=M*_+A*F+y*R+C*N,r[11]=M*E+A*P+y*L+C*z,r[15]=M*V+A*S+y*O+C*Y,this}multiplyScalar(t){let e=this.elements;return e[0]*=t,e[4]*=t,e[8]*=t,e[12]*=t,e[1]*=t,e[5]*=t,e[9]*=t,e[13]*=t,e[2]*=t,e[6]*=t,e[10]*=t,e[14]*=t,e[3]*=t,e[7]*=t,e[11]*=t,e[15]*=t,this}determinant(){let t=this.elements,e=t[0],n=t[4],s=t[8],r=t[12],a=t[1],o=t[5],c=t[9],l=t[13],h=t[2],d=t[6],u=t[10],m=t[14],g=t[3],x=t[7],p=t[11],f=t[15],M=c*m-l*u,A=o*m-l*d,y=o*u-c*d,C=a*m-l*h,T=a*u-c*h,_=a*d-o*h;return e*(x*M-p*A+f*y)-n*(g*M-p*C+f*T)+s*(g*A-x*C+f*_)-r*(g*y-x*T+p*_)}determinantAffine(){let t=this.elements,e=t[0],n=t[4],s=t[8],r=t[1],a=t[5],o=t[9],c=t[2],l=t[6],h=t[10];return e*(a*h-o*l)-n*(r*h-o*c)+s*(r*l-a*c)}transpose(){let t=this.elements,e;return e=t[1],t[1]=t[4],t[4]=e,e=t[2],t[2]=t[8],t[8]=e,e=t[6],t[6]=t[9],t[9]=e,e=t[3],t[3]=t[12],t[12]=e,e=t[7],t[7]=t[13],t[13]=e,e=t[11],t[11]=t[14],t[14]=e,this}setPosition(t,e,n){let s=this.elements;return t.isVector3?(s[12]=t.x,s[13]=t.y,s[14]=t.z):(s[12]=t,s[13]=e,s[14]=n),this}invert(){let t=this.elements,e=t[0],n=t[1],s=t[2],r=t[3],a=t[4],o=t[5],c=t[6],l=t[7],h=t[8],d=t[9],u=t[10],m=t[11],g=t[12],x=t[13],p=t[14],f=t[15],M=e*o-n*a,A=e*c-s*a,y=e*l-r*a,C=n*c-s*o,T=n*l-r*o,_=s*l-r*c,E=h*x-d*g,V=h*p-u*g,B=h*f-m*g,F=d*p-u*x,P=d*f-m*x,S=u*f-m*p,w=M*S-A*P+y*F+C*B-T*V+_*E;if(w===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let R=1/w;return t[0]=(o*S-c*P+l*F)*R,t[1]=(s*P-n*S-r*F)*R,t[2]=(x*_-p*T+f*C)*R,t[3]=(u*T-d*_-m*C)*R,t[4]=(c*B-a*S-l*V)*R,t[5]=(e*S-s*B+r*V)*R,t[6]=(p*y-g*_-f*A)*R,t[7]=(h*_-u*y+m*A)*R,t[8]=(a*P-o*B+l*E)*R,t[9]=(n*B-e*P-r*E)*R,t[10]=(g*T-x*y+f*M)*R,t[11]=(d*y-h*T-m*M)*R,t[12]=(o*V-a*F-c*E)*R,t[13]=(e*F-n*V+s*E)*R,t[14]=(x*A-g*C-p*M)*R,t[15]=(h*C-d*A+u*M)*R,this}scale(t){let e=this.elements,n=t.x,s=t.y,r=t.z;return e[0]*=n,e[4]*=s,e[8]*=r,e[1]*=n,e[5]*=s,e[9]*=r,e[2]*=n,e[6]*=s,e[10]*=r,e[3]*=n,e[7]*=s,e[11]*=r,this}getMaxScaleOnAxis(){let t=this.elements,e=t[0]*t[0]+t[1]*t[1]+t[2]*t[2],n=t[4]*t[4]+t[5]*t[5]+t[6]*t[6],s=t[8]*t[8]+t[9]*t[9]+t[10]*t[10];return Math.sqrt(Math.max(e,n,s))}makeTranslation(t,e,n){return t.isVector3?this.set(1,0,0,t.x,0,1,0,t.y,0,0,1,t.z,0,0,0,1):this.set(1,0,0,t,0,1,0,e,0,0,1,n,0,0,0,1),this}makeRotationX(t){let e=Math.cos(t),n=Math.sin(t);return this.set(1,0,0,0,0,e,-n,0,0,n,e,0,0,0,0,1),this}makeRotationY(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,0,n,0,0,1,0,0,-n,0,e,0,0,0,0,1),this}makeRotationZ(t){let e=Math.cos(t),n=Math.sin(t);return this.set(e,-n,0,0,n,e,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(t,e){let n=Math.cos(e),s=Math.sin(e),r=1-n,a=t.x,o=t.y,c=t.z,l=r*a,h=r*o;return this.set(l*a+n,l*o-s*c,l*c+s*o,0,l*o+s*c,h*o+n,h*c-s*a,0,l*c-s*o,h*c+s*a,r*c*c+n,0,0,0,0,1),this}makeScale(t,e,n){return this.set(t,0,0,0,0,e,0,0,0,0,n,0,0,0,0,1),this}makeShear(t,e,n,s,r,a){return this.set(1,n,r,0,t,1,a,0,e,s,1,0,0,0,0,1),this}compose(t,e,n){let s=this.elements,r=e._x,a=e._y,o=e._z,c=e._w,l=r+r,h=a+a,d=o+o,u=r*l,m=r*h,g=r*d,x=a*h,p=a*d,f=o*d,M=c*l,A=c*h,y=c*d,C=n.x,T=n.y,_=n.z;return s[0]=(1-(x+f))*C,s[1]=(m+y)*C,s[2]=(g-A)*C,s[3]=0,s[4]=(m-y)*T,s[5]=(1-(u+f))*T,s[6]=(p+M)*T,s[7]=0,s[8]=(g+A)*_,s[9]=(p-M)*_,s[10]=(1-(u+x))*_,s[11]=0,s[12]=t.x,s[13]=t.y,s[14]=t.z,s[15]=1,this}decompose(t,e,n){let s=this.elements;t.x=s[12],t.y=s[13],t.z=s[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),e.identity(),this;let a=Qi.set(s[0],s[1],s[2]).length(),o=Qi.set(s[4],s[5],s[6]).length(),c=Qi.set(s[8],s[9],s[10]).length();r<0&&(a=-a),Pn.copy(this);let l=1/a,h=1/o,d=1/c;return Pn.elements[0]*=l,Pn.elements[1]*=l,Pn.elements[2]*=l,Pn.elements[4]*=h,Pn.elements[5]*=h,Pn.elements[6]*=h,Pn.elements[8]*=d,Pn.elements[9]*=d,Pn.elements[10]*=d,e.setFromRotationMatrix(Pn),n.x=a,n.y=o,n.z=c,this}makePerspective(t,e,n,s,r,a,o=Sn,c=!1){let l=this.elements,h=2*r/(e-t),d=2*r/(n-s),u=(e+t)/(e-t),m=(n+s)/(n-s),g,x;if(c)g=r/(a-r),x=a*r/(a-r);else if(o===Sn)g=-(a+r)/(a-r),x=-2*a*r/(a-r);else if(o===fs)g=-a/(a-r),x=-a*r/(a-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return l[0]=h,l[4]=0,l[8]=u,l[12]=0,l[1]=0,l[5]=d,l[9]=m,l[13]=0,l[2]=0,l[6]=0,l[10]=g,l[14]=x,l[3]=0,l[7]=0,l[11]=-1,l[15]=0,this}makeOrthographic(t,e,n,s,r,a,o=Sn,c=!1){let l=this.elements,h=2/(e-t),d=2/(n-s),u=-(e+t)/(e-t),m=-(n+s)/(n-s),g,x;if(c)g=1/(a-r),x=a/(a-r);else if(o===Sn)g=-2/(a-r),x=-(a+r)/(a-r);else if(o===fs)g=-1/(a-r),x=-r/(a-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return l[0]=h,l[4]=0,l[8]=0,l[12]=u,l[1]=0,l[5]=d,l[9]=0,l[13]=m,l[2]=0,l[6]=0,l[10]=g,l[14]=x,l[3]=0,l[7]=0,l[11]=0,l[15]=1,this}equals(t){let e=this.elements,n=t.elements;for(let s=0;s<16;s++)if(e[s]!==n[s])return!1;return!0}fromArray(t,e=0){for(let n=0;n<16;n++)this.elements[n]=t[n+e];return this}toArray(t=[],e=0){let n=this.elements;return t[e]=n[0],t[e+1]=n[1],t[e+2]=n[2],t[e+3]=n[3],t[e+4]=n[4],t[e+5]=n[5],t[e+6]=n[6],t[e+7]=n[7],t[e+8]=n[8],t[e+9]=n[9],t[e+10]=n[10],t[e+11]=n[11],t[e+12]=n[12],t[e+13]=n[13],t[e+14]=n[14],t[e+15]=n[15],t}},Qi=new J,Pn=new Ce,Gu=new J(0,0,0),ku=new J(1,1,1),pi=new J,Rr=new J,pn=new J,Al=new Ce,El=new Be,cn=class i{constructor(t=0,e=0,n=0,s=i.DEFAULT_ORDER){this.isEuler=!0,this._x=t,this._y=e,this._z=n,this._order=s}get x(){return this._x}set x(t){this._x=t,this._onChangeCallback()}get y(){return this._y}set y(t){this._y=t,this._onChangeCallback()}get z(){return this._z}set z(t){this._z=t,this._onChangeCallback()}get order(){return this._order}set order(t){this._order=t,this._onChangeCallback()}set(t,e,n,s=this._order){return this._x=t,this._y=e,this._z=n,this._order=s,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(t){return this._x=t._x,this._y=t._y,this._z=t._z,this._order=t._order,this._onChangeCallback(),this}setFromRotationMatrix(t,e=this._order,n=!0){let s=t.elements,r=s[0],a=s[4],o=s[8],c=s[1],l=s[5],h=s[9],d=s[2],u=s[6],m=s[10];switch(e){case"XYZ":this._y=Math.asin(_e(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-h,m),this._z=Math.atan2(-a,r)):(this._x=Math.atan2(u,l),this._z=0);break;case"YXZ":this._x=Math.asin(-_e(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(o,m),this._z=Math.atan2(c,l)):(this._y=Math.atan2(-d,r),this._z=0);break;case"ZXY":this._x=Math.asin(_e(u,-1,1)),Math.abs(u)<.9999999?(this._y=Math.atan2(-d,m),this._z=Math.atan2(-a,l)):(this._y=0,this._z=Math.atan2(c,r));break;case"ZYX":this._y=Math.asin(-_e(d,-1,1)),Math.abs(d)<.9999999?(this._x=Math.atan2(u,m),this._z=Math.atan2(c,r)):(this._x=0,this._z=Math.atan2(-a,l));break;case"YZX":this._z=Math.asin(_e(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-h,l),this._y=Math.atan2(-d,r)):(this._x=0,this._y=Math.atan2(o,m));break;case"XZY":this._z=Math.asin(-_e(a,-1,1)),Math.abs(a)<.9999999?(this._x=Math.atan2(u,l),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-h,m),this._y=0);break;default:ee("Euler: .setFromRotationMatrix() encountered an unknown order: "+e)}return this._order=e,n===!0&&this._onChangeCallback(),this}setFromQuaternion(t,e,n){return Al.makeRotationFromQuaternion(t),this.setFromRotationMatrix(Al,e,n)}setFromVector3(t,e=this._order){return this.set(t.x,t.y,t.z,e)}reorder(t){return El.setFromEuler(this),this.setFromQuaternion(El,t)}equals(t){return t._x===this._x&&t._y===this._y&&t._z===this._z&&t._order===this._order}fromArray(t){return this._x=t[0],this._y=t[1],this._z=t[2],t[3]!==void 0&&(this._order=t[3]),this._onChangeCallback(),this}toArray(t=[],e=0){return t[e]=this._x,t[e+1]=this._y,t[e+2]=this._z,t[e+3]=this._order,t}_onChange(t){return this._onChangeCallback=t,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};cn.DEFAULT_ORDER="XYZ";var ks=class{constructor(){this.mask=1}set(t){this.mask=(1<<t|0)>>>0}enable(t){this.mask|=1<<t|0}enableAll(){this.mask=-1}toggle(t){this.mask^=1<<t|0}disable(t){this.mask&=~(1<<t|0)}disableAll(){this.mask=0}test(t){return(this.mask&t.mask)!==0}isEnabled(t){return(this.mask&(1<<t|0))!==0}},Vu=0,Cl=new J,ji=new Be,ti=new Ce,Ir=new J,Ds=new J,Hu=new J,Wu=new Be,Rl=new J(1,0,0),Il=new J(0,1,0),Pl=new J(0,0,1),Ll={type:"added"},qu={type:"removed"},ts={type:"childadded",child:null},Vo={type:"childremoved",child:null},Ho=!0,Wo=!0,ln=class i extends Yn{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Vu++}),this.uuid=hr(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let t=new J,e=new cn,n=new Be,s=new J(1,1,1);function r(){n.setFromEuler(e,!1)}function a(){e.setFromQuaternion(n,void 0,!1)}e._onChange(r),n._onChange(a),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:t},rotation:{configurable:!0,enumerable:!0,value:e},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:s},modelViewMatrix:{value:new Ce},normalMatrix:{value:new ie}}),this.matrix=new Ce,this.matrixWorld=new Ce,this.matrixAutoUpdate=Ho,this.matrixWorldAutoUpdate=Wo,this.matrixWorldNeedsUpdate=!1,this.layers=new ks,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(t){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(t),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(t){return this.quaternion.premultiply(t),this}setRotationFromAxisAngle(t,e){this.quaternion.setFromAxisAngle(t,e)}setRotationFromEuler(t){this.quaternion.setFromEuler(t,!0)}setRotationFromMatrix(t){this.quaternion.setFromRotationMatrix(t)}setRotationFromQuaternion(t){this.quaternion.copy(t)}rotateOnAxis(t,e){return ji.setFromAxisAngle(t,e),this.quaternion.multiply(ji),this}rotateOnWorldAxis(t,e){return ji.setFromAxisAngle(t,e),this.quaternion.premultiply(ji),this}rotateX(t){return this.rotateOnAxis(Rl,t)}rotateY(t){return this.rotateOnAxis(Il,t)}rotateZ(t){return this.rotateOnAxis(Pl,t)}translateOnAxis(t,e){return Cl.copy(t).applyQuaternion(this.quaternion),this.position.add(Cl.multiplyScalar(e)),this}translateX(t){return this.translateOnAxis(Rl,t)}translateY(t){return this.translateOnAxis(Il,t)}translateZ(t){return this.translateOnAxis(Pl,t)}localToWorld(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(this.matrixWorld)}worldToLocal(t){return this.updateWorldMatrix(!0,!1),t.applyMatrix4(ti.copy(this.matrixWorld).invert())}lookAt(t,e,n){t.isVector3?Ir.copy(t):Ir.set(t,e,n);let s=this.parent;this.updateWorldMatrix(!0,!1),Ds.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?ti.lookAt(Ds,Ir,this.up):ti.lookAt(Ir,Ds,this.up),this.quaternion.setFromRotationMatrix(ti),s&&(ti.extractRotation(s.matrixWorld),ji.setFromRotationMatrix(ti),this.quaternion.premultiply(ji.invert()))}add(t){if(arguments.length>1){for(let e=0;e<arguments.length;e++)this.add(arguments[e]);return this}return t===this?(Qt("Object3D.add: object can't be added as a child of itself.",t),this):(t&&t.isObject3D?(t.removeFromParent(),t.parent=this,this.children.push(t),t.dispatchEvent(Ll),ts.child=t,this.dispatchEvent(ts),ts.child=null):Qt("Object3D.add: object not an instance of THREE.Object3D.",t),this)}remove(t){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let e=this.children.indexOf(t);return e!==-1&&(t.parent=null,this.children.splice(e,1),t.dispatchEvent(qu),Vo.child=t,this.dispatchEvent(Vo),Vo.child=null),this}removeFromParent(){let t=this.parent;return t!==null&&t.remove(this),this}clear(){return this.remove(...this.children)}attach(t){return this.updateWorldMatrix(!0,!1),ti.copy(this.matrixWorld).invert(),t.parent!==null&&(t.parent.updateWorldMatrix(!0,!1),ti.multiply(t.parent.matrixWorld)),t.applyMatrix4(ti),t.removeFromParent(),t.parent=this,this.children.push(t),t.updateWorldMatrix(!1,!0),t.dispatchEvent(Ll),ts.child=t,this.dispatchEvent(ts),ts.child=null,this}getObjectById(t){return this.getObjectByProperty("id",t)}getObjectByName(t){return this.getObjectByProperty("name",t)}getObjectByProperty(t,e){if(this[t]===e)return this;for(let n=0,s=this.children.length;n<s;n++){let a=this.children[n].getObjectByProperty(t,e);if(a!==void 0)return a}}getObjectsByProperty(t,e,n=[]){this[t]===e&&n.push(this);let s=this.children;for(let r=0,a=s.length;r<a;r++)s[r].getObjectsByProperty(t,e,n);return n}getWorldPosition(t){return this.updateWorldMatrix(!0,!1),t.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ds,t,Hu),t}getWorldScale(t){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Ds,Wu,t),t}getWorldDirection(t){this.updateWorldMatrix(!0,!1);let e=this.matrixWorld.elements;return t.set(e[8],e[9],e[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(t){t(this);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].traverse(t)}traverseVisible(t){if(this.visible===!1)return;t(this);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].traverseVisible(t)}traverseAncestors(t){let e=this.parent;e!==null&&(t(e),e.traverseAncestors(t))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let t=this.pivot;if(t!==null){let e=t.x,n=t.y,s=t.z,r=this.matrix.elements;r[12]+=e-r[0]*e-r[4]*n-r[8]*s,r[13]+=n-r[1]*e-r[5]*n-r[9]*s,r[14]+=s-r[2]*e-r[6]*n-r[10]*s}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(t){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||t)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,t=!0);let e=this.children;for(let n=0,s=e.length;n<s;n++)e[n].updateMatrixWorld(t)}updateWorldMatrix(t,e,n=!1){let s=this.parent;if(t===!0&&s!==null&&s.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),e===!0){let r=this.children;for(let a=0,o=r.length;a<o;a++)r[a].updateWorldMatrix(!1,!0,n)}return n}toJSON(t){let e=t===void 0||typeof t=="string",n={};e&&(t={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let s={};s.uuid=this.uuid,s.type=this.type,s.name=this.name,s.castShadow=this.castShadow,s.receiveShadow=this.receiveShadow,s.visible=this.visible,s.frustumCulled=this.frustumCulled,s.renderOrder=this.renderOrder,s.static=this.static,s.matrixAutoUpdate=this.matrixAutoUpdate,s.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(s.userData=this.userData),s.layers=this.layers.mask,s.matrix=this.matrix.toArray(),s.up=this.up.toArray(),this.pivot!==null&&(s.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(s.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(s.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(s.count=this.count),this.isInstancedMesh&&(s.type="InstancedMesh",s.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(s.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(s.morphTexture=this.morphTexture.toJSON(t))),this.isBatchedMesh&&(s.type="BatchedMesh",s.perObjectFrustumCulled=this.perObjectFrustumCulled,s.sortObjects=this.sortObjects,s.drawRanges=this._drawRanges,s.reservedRanges=this._reservedRanges,s.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),s.instanceInfo=this._instanceInfo.map(o=>({...o})),s.availableInstanceIds=this._availableInstanceIds.slice(),s.availableGeometryIds=this._availableGeometryIds.slice(),s.nextIndexStart=this._nextIndexStart,s.nextVertexStart=this._nextVertexStart,s.geometryCount=this._geometryCount,s.maxInstanceCount=this._maxInstanceCount,s.maxVertexCount=this._maxVertexCount,s.maxIndexCount=this._maxIndexCount,s.geometryInitialized=this._geometryInitialized,s.matricesTexture=this._matricesTexture.toJSON(t),s.indirectTexture=this._indirectTexture.toJSON(t),this._colorsTexture!==null&&(s.colorsTexture=this._colorsTexture.toJSON(t)),this.boundingSphere!==null&&(s.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(s.boundingBox=this.boundingBox.toJSON()));function r(o,c){return o[c.uuid]===void 0&&(o[c.uuid]=c.toJSON(t)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?s.background=this.background.toJSON():this.background.isTexture&&(s.background=this.background.toJSON(t).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(s.environment=this.environment.toJSON(t).uuid);else if(this.isMesh||this.isLine||this.isPoints){s.geometry=r(t.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let c=o.shapes;if(Array.isArray(c))for(let l=0,h=c.length;l<h;l++){let d=c[l];r(t.shapes,d)}else r(t.shapes,c)}}if(this.isSkinnedMesh&&(s.bindMode=this.bindMode,s.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(t.skeletons,this.skeleton),s.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let c=0,l=this.material.length;c<l;c++)o.push(r(t.materials,this.material[c]));s.material=o}else s.material=r(t.materials,this.material);if(this.children.length>0){s.children=[];for(let o=0;o<this.children.length;o++)s.children.push(this.children[o].toJSON(t).object)}if(this.animations.length>0){s.animations=[];for(let o=0;o<this.animations.length;o++){let c=this.animations[o];s.animations.push(r(t.animations,c))}}if(e){let o=a(t.geometries),c=a(t.materials),l=a(t.textures),h=a(t.images),d=a(t.shapes),u=a(t.skeletons),m=a(t.animations),g=a(t.nodes);o.length>0&&(n.geometries=o),c.length>0&&(n.materials=c),l.length>0&&(n.textures=l),h.length>0&&(n.images=h),d.length>0&&(n.shapes=d),u.length>0&&(n.skeletons=u),m.length>0&&(n.animations=m),g.length>0&&(n.nodes=g)}return n.object=s,n;function a(o){let c=[];for(let l in o){let h=o[l];delete h.metadata,c.push(h)}return c}}clone(t){return new this.constructor().copy(this,t)}copy(t,e=!0){if(this.name=t.name,this.up.copy(t.up),this.position.copy(t.position),this.rotation.order=t.rotation.order,this.quaternion.copy(t.quaternion),this.scale.copy(t.scale),this.pivot=t.pivot!==null?t.pivot.clone():null,this.matrix.copy(t.matrix),this.matrixWorld.copy(t.matrixWorld),this.matrixAutoUpdate=t.matrixAutoUpdate,this.matrixWorldAutoUpdate=t.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=t.matrixWorldNeedsUpdate,this.layers.mask=t.layers.mask,this.visible=t.visible,this.castShadow=t.castShadow,this.receiveShadow=t.receiveShadow,this.frustumCulled=t.frustumCulled,this.renderOrder=t.renderOrder,this.static=t.static,this.animations=t.animations.slice(),this.userData=JSON.parse(JSON.stringify(t.userData)),e===!0)for(let n=0;n<t.children.length;n++){let s=t.children[n];this.add(s.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return Tn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Ho}static set DEFAULT_MATRIX_AUTO_UPDATE(t){Tn('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),Ho=t}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return Tn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Wo}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(t){Tn('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),Wo=t}};ln.DEFAULT_UP=new J(0,1,0);var re=class extends ln{constructor(){super(),this.isGroup=!0,this.type="Group"}},Xu={type:"move"},ms=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new re,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new re,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new J,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new J),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new re,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new J,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new J,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(t){return this._targetRay!==null&&this._targetRay.dispatchEvent(t),this._grip!==null&&this._grip.dispatchEvent(t),this._hand!==null&&this._hand.dispatchEvent(t),this}connect(t){if(t&&t.hand){let e=this._hand;if(e)for(let n of t.hand.values())this._getHandJoint(e,n)}return this.dispatchEvent({type:"connected",data:t}),this}disconnect(t){return this.dispatchEvent({type:"disconnected",data:t}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(t,e,n){let s=null,r=null,a=null,o=this._targetRay,c=this._grip,l=this._hand;if(t&&e.session.visibilityState!=="visible-blurred"){if(l&&t.hand){a=!0;for(let x of t.hand.values()){let p=e.getJointPose(x,n),f=this._getHandJoint(l,x);p!==null&&(f.matrix.fromArray(p.transform.matrix),f.matrix.decompose(f.position,f.quaternion,f.scale),f.matrixWorldNeedsUpdate=!0,f.jointRadius=p.radius),f.visible=p!==null}let h=l.joints["index-finger-tip"],d=l.joints["thumb-tip"],u=h.position.distanceTo(d.position),m=.02,g=.005;l.inputState.pinching&&u>m+g?(l.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:t.handedness,target:this})):!l.inputState.pinching&&u<=m-g&&(l.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:t.handedness,target:this}))}else c!==null&&t.gripSpace&&(r=e.getPose(t.gripSpace,n),r!==null&&(c.matrix.fromArray(r.transform.matrix),c.matrix.decompose(c.position,c.quaternion,c.scale),c.matrixWorldNeedsUpdate=!0,r.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(r.linearVelocity)):c.hasLinearVelocity=!1,r.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(r.angularVelocity)):c.hasAngularVelocity=!1,c.eventsEnabled&&c.dispatchEvent({type:"gripUpdated",data:t,target:this})));o!==null&&(s=e.getPose(t.targetRaySpace,n),s===null&&r!==null&&(s=r),s!==null&&(o.matrix.fromArray(s.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,s.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(s.linearVelocity)):o.hasLinearVelocity=!1,s.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(s.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent(Xu)))}return o!==null&&(o.visible=s!==null),c!==null&&(c.visible=r!==null),l!==null&&(l.visible=a!==null),this}_getHandJoint(t,e){if(t.joints[e.jointName]===void 0){let n=new re;n.matrixAutoUpdate=!1,n.visible=!1,t.joints[e.jointName]=n,t.add(n)}return t.joints[e.jointName]}},Ph={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},Ln={h:0,s:0,l:0},Di={h:0,s:0,l:0};function qo(i,t,e){return e<0&&(e+=1),e>1&&(e-=1),e<1/6?i+(t-i)*6*e:e<1/2?t:e<2/3?i+(t-i)*6*(2/3-e):i}var se=class{constructor(t,e,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(t,e,n)}set(t,e,n){if(e===void 0&&n===void 0){let s=t;s&&s.isColor?this.copy(s):typeof s=="number"?this.setHex(s):typeof s=="string"&&this.setStyle(s)}else this.setRGB(t,e,n);return this}setScalar(t){return this.r=t,this.g=t,this.b=t,this}setHex(t,e=gn){return t=Math.floor(t),this.r=(t>>16&255)/255,this.g=(t>>8&255)/255,this.b=(t&255)/255,ve.colorSpaceToWorking(this,e),this}setRGB(t,e,n,s=ve.workingColorSpace){return this.r=t,this.g=e,this.b=n,ve.colorSpaceToWorking(this,s),this}setHSL(t,e,n,s=ve.workingColorSpace){if(t=Nu(t,1),e=_e(e,0,1),n=_e(n,0,1),e===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+e):n+e-n*e,a=2*n-r;this.r=qo(a,r,t+1/3),this.g=qo(a,r,t),this.b=qo(a,r,t-1/3)}return ve.colorSpaceToWorking(this,s),this}setStyle(t,e=gn){function n(r){r!==void 0&&parseFloat(r)<1&&ee("Color: Alpha component of "+t+" will be ignored.")}let s;if(s=/^(\w+)\(([^\)]*)\)/.exec(t)){let r,a=s[1],o=s[2];switch(a){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,e);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,e);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,e);break;default:ee("Color: Unknown color model "+t)}}else if(s=/^\#([A-Fa-f\d]+)$/.exec(t)){let r=s[1],a=r.length;if(a===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,e);if(a===6)return this.setHex(parseInt(r,16),e);ee("Color: Invalid hex color "+t)}else if(t&&t.length>0)return this.setColorName(t,e);return this}setColorName(t,e=gn){let n=Ph[t.toLowerCase()];return n!==void 0?this.setHex(n,e):ee("Color: Unknown color "+t),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(t){return this.r=t.r,this.g=t.g,this.b=t.b,this}copySRGBToLinear(t){return this.r=ri(t.r),this.g=ri(t.g),this.b=ri(t.b),this}copyLinearToSRGB(t){return this.r=hs(t.r),this.g=hs(t.g),this.b=hs(t.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(t=gn){return ve.workingToColorSpace(je.copy(this),t),Math.round(_e(je.r*255,0,255))*65536+Math.round(_e(je.g*255,0,255))*256+Math.round(_e(je.b*255,0,255))}getHexString(t=gn){return("000000"+this.getHex(t).toString(16)).slice(-6)}getHSL(t,e=ve.workingColorSpace){ve.workingToColorSpace(je.copy(this),e);let n=je.r,s=je.g,r=je.b,a=Math.max(n,s,r),o=Math.min(n,s,r),c,l,h=(o+a)/2;if(o===a)c=0,l=0;else{let d=a-o;switch(l=h<=.5?d/(a+o):d/(2-a-o),a){case n:c=(s-r)/d+(s<r?6:0);break;case s:c=(r-n)/d+2;break;case r:c=(n-s)/d+4;break}c/=6}return t.h=c,t.s=l,t.l=h,t}getRGB(t,e=ve.workingColorSpace){return ve.workingToColorSpace(je.copy(this),e),t.r=je.r,t.g=je.g,t.b=je.b,t}getStyle(t=gn){ve.workingToColorSpace(je.copy(this),t);let e=je.r,n=je.g,s=je.b;return t!==gn?`color(${t} ${e.toFixed(3)} ${n.toFixed(3)} ${s.toFixed(3)})`:`rgb(${Math.round(e*255)},${Math.round(n*255)},${Math.round(s*255)})`}offsetHSL(t,e,n){return this.getHSL(Ln),this.setHSL(Ln.h+t,Ln.s+e,Ln.l+n)}add(t){return this.r+=t.r,this.g+=t.g,this.b+=t.b,this}addColors(t,e){return this.r=t.r+e.r,this.g=t.g+e.g,this.b=t.b+e.b,this}addScalar(t){return this.r+=t,this.g+=t,this.b+=t,this}sub(t){return this.r=Math.max(0,this.r-t.r),this.g=Math.max(0,this.g-t.g),this.b=Math.max(0,this.b-t.b),this}multiply(t){return this.r*=t.r,this.g*=t.g,this.b*=t.b,this}multiplyScalar(t){return this.r*=t,this.g*=t,this.b*=t,this}lerp(t,e){return this.r+=(t.r-this.r)*e,this.g+=(t.g-this.g)*e,this.b+=(t.b-this.b)*e,this}lerpColors(t,e,n){return this.r=t.r+(e.r-t.r)*n,this.g=t.g+(e.g-t.g)*n,this.b=t.b+(e.b-t.b)*n,this}lerpHSL(t,e){this.getHSL(Ln),t.getHSL(Di),Ln.s===0&&(Ln.h=Di.h),Di.s===0&&(Di.h=Ln.h);let n=Oo(Ln.h,Di.h,e),s=Oo(Ln.s,Di.s,e),r=Oo(Ln.l,Di.l,e);return this.setHSL(n,s,r),this}setFromVector3(t){return this.r=t.x,this.g=t.y,this.b=t.z,this}applyMatrix3(t){let e=this.r,n=this.g,s=this.b,r=t.elements;return this.r=r[0]*e+r[3]*n+r[6]*s,this.g=r[1]*e+r[4]*n+r[7]*s,this.b=r[2]*e+r[5]*n+r[8]*s,this}equals(t){return t.r===this.r&&t.g===this.g&&t.b===this.b}fromArray(t,e=0){return this.r=t[e],this.g=t[e+1],this.b=t[e+2],this}toArray(t=[],e=0){return t[e]=this.r,t[e+1]=this.g,t[e+2]=this.b,t}fromBufferAttribute(t,e){return this.r=t.getX(e),this.g=t.getY(e),this.b=t.getZ(e),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},je=new se;se.NAMES=Ph;var Vs=class extends ln{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new cn,this.environmentIntensity=1,this.environmentRotation=new cn,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(t,e){return super.copy(t,e),this.background=t.background!==null?t.background.clone():null,this.environment=t.environment!==null?t.environment.clone():null,this.fog=t.fog!==null?t.fog.clone():null,this.backgroundBlurriness=t.backgroundBlurriness,this.backgroundIntensity=t.backgroundIntensity,this.backgroundRotation.copy(t.backgroundRotation),this.environmentIntensity=t.environmentIntensity,this.environmentRotation.copy(t.environmentRotation),this.overrideMaterial=t.overrideMaterial!==null?t.overrideMaterial.clone():null,this.matrixAutoUpdate=t.matrixAutoUpdate,this}toJSON(t){let e=super.toJSON(t);return this.fog!==null&&(e.object.fog=this.fog.toJSON()),e.object.backgroundBlurriness=this.backgroundBlurriness,e.object.backgroundIntensity=this.backgroundIntensity,e.object.backgroundRotation=this.backgroundRotation.toArray(),e.object.environmentIntensity=this.environmentIntensity,e.object.environmentRotation=this.environmentRotation.toArray(),e}},Dn=new J,ei=new J,Xo=new J,ni=new J,es=new J,ns=new J,Dl=new J,Yo=new J,Zo=new J,Jo=new J,$o=new Re,Ko=new Re,Qo=new Re,Hs=class i{constructor(t=new J,e=new J,n=new J){this.a=t,this.b=e,this.c=n}static getNormal(t,e,n,s){s.subVectors(n,e),Dn.subVectors(t,e),s.cross(Dn);let r=s.lengthSq();return r>0?s.multiplyScalar(1/Math.sqrt(r)):s.set(0,0,0)}static getBarycoord(t,e,n,s,r){Dn.subVectors(s,e),ei.subVectors(n,e),Xo.subVectors(t,e);let a=Dn.dot(Dn),o=Dn.dot(ei),c=Dn.dot(Xo),l=ei.dot(ei),h=ei.dot(Xo),d=a*l-o*o;if(d===0)return r.set(0,0,0),null;let u=1/d,m=(l*c-o*h)*u,g=(a*h-o*c)*u;return r.set(1-m-g,g,m)}static containsPoint(t,e,n,s){return this.getBarycoord(t,e,n,s,ni)===null?!1:ni.x>=0&&ni.y>=0&&ni.x+ni.y<=1}static getInterpolation(t,e,n,s,r,a,o,c){return this.getBarycoord(t,e,n,s,ni)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(r,ni.x),c.addScaledVector(a,ni.y),c.addScaledVector(o,ni.z),c)}static getInterpolatedAttribute(t,e,n,s,r,a){return $o.setScalar(0),Ko.setScalar(0),Qo.setScalar(0),$o.fromBufferAttribute(t,e),Ko.fromBufferAttribute(t,n),Qo.fromBufferAttribute(t,s),a.setScalar(0),a.addScaledVector($o,r.x),a.addScaledVector(Ko,r.y),a.addScaledVector(Qo,r.z),a}static isFrontFacing(t,e,n,s){return Dn.subVectors(n,e),ei.subVectors(t,e),Dn.cross(ei).dot(s)<0}set(t,e,n){return this.a.copy(t),this.b.copy(e),this.c.copy(n),this}setFromPointsAndIndices(t,e,n,s){return this.a.copy(t[e]),this.b.copy(t[n]),this.c.copy(t[s]),this}setFromAttributeAndIndices(t,e,n,s){return this.a.fromBufferAttribute(t,e),this.b.fromBufferAttribute(t,n),this.c.fromBufferAttribute(t,s),this}clone(){return new this.constructor().copy(this)}copy(t){return this.a.copy(t.a),this.b.copy(t.b),this.c.copy(t.c),this}getArea(){return Dn.subVectors(this.c,this.b),ei.subVectors(this.a,this.b),Dn.cross(ei).length()*.5}getMidpoint(t){return t.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(t){return i.getNormal(this.a,this.b,this.c,t)}getPlane(t){return t.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(t,e){return i.getBarycoord(t,this.a,this.b,this.c,e)}getInterpolation(t,e,n,s,r){return i.getInterpolation(t,this.a,this.b,this.c,e,n,s,r)}containsPoint(t){return i.containsPoint(t,this.a,this.b,this.c)}isFrontFacing(t){return i.isFrontFacing(this.a,this.b,this.c,t)}intersectsBox(t){return t.intersectsTriangle(this)}closestPointToPoint(t,e){let n=this.a,s=this.b,r=this.c,a,o;es.subVectors(s,n),ns.subVectors(r,n),Yo.subVectors(t,n);let c=es.dot(Yo),l=ns.dot(Yo);if(c<=0&&l<=0)return e.copy(n);Zo.subVectors(t,s);let h=es.dot(Zo),d=ns.dot(Zo);if(h>=0&&d<=h)return e.copy(s);let u=c*d-h*l;if(u<=0&&c>=0&&h<=0&&c-h>0)return a=c/(c-h),e.copy(n).addScaledVector(es,a);Jo.subVectors(t,r);let m=es.dot(Jo),g=ns.dot(Jo);if(g>=0&&m<=g)return e.copy(r);let x=m*l-c*g;if(x<=0&&l>=0&&g<=0)return o=l/(l-g),e.copy(n).addScaledVector(ns,o);let p=h*g-m*d;if(p<=0&&d-h>=0&&m-g>=0)return Dl.subVectors(r,s),o=(d-h)/(d-h+(m-g)),e.copy(s).addScaledVector(Dl,o);let f=1/(p+x+u);return a=x*f,o=u*f,e.copy(n).addScaledVector(es,a).addScaledVector(ns,o)}equals(t){return t.a.equals(this.a)&&t.b.equals(this.b)&&t.c.equals(this.c)}},vi=class{constructor(t=new J(1/0,1/0,1/0),e=new J(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=t,this.max=e}set(t,e){return this.min.copy(t),this.max.copy(e),this}setFromArray(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e+=3)this.expandByPoint(Nn.fromArray(t,e));return this}setFromBufferAttribute(t){this.makeEmpty();for(let e=0,n=t.count;e<n;e++)this.expandByPoint(Nn.fromBufferAttribute(t,e));return this}setFromPoints(t){this.makeEmpty();for(let e=0,n=t.length;e<n;e++)this.expandByPoint(t[e]);return this}setFromCenterAndSize(t,e){let n=Nn.copy(e).multiplyScalar(.5);return this.min.copy(t).sub(n),this.max.copy(t).add(n),this}setFromObject(t,e=!1){return this.makeEmpty(),this.expandByObject(t,e)}clone(){return new this.constructor().copy(this)}copy(t){return this.min.copy(t.min),this.max.copy(t.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(t){return this.isEmpty()?t.set(0,0,0):t.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(t){return this.isEmpty()?t.set(0,0,0):t.subVectors(this.max,this.min)}expandByPoint(t){return this.min.min(t),this.max.max(t),this}expandByVector(t){return this.min.sub(t),this.max.add(t),this}expandByScalar(t){return this.min.addScalar(-t),this.max.addScalar(t),this}expandByObject(t,e=!1){t.updateWorldMatrix(!1,!1);let n=t.geometry;if(n!==void 0){let r=n.getAttribute("position");if(e===!0&&r!==void 0&&t.isInstancedMesh!==!0&&t.isBatchedMesh!==!0)for(let a=0,o=r.count;a<o;a++)t.isMesh===!0?t.getVertexPosition(a,Nn):Nn.fromBufferAttribute(r,a),Nn.applyMatrix4(t.matrixWorld),this.expandByPoint(Nn);else t.boundingBox!==void 0?(t.boundingBox===null&&t.computeBoundingBox(),Pr.copy(t.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Pr.copy(n.boundingBox)),Pr.applyMatrix4(t.matrixWorld),this.union(Pr)}let s=t.children;for(let r=0,a=s.length;r<a;r++)this.expandByObject(s[r],e);return this}containsPoint(t){return t.x>=this.min.x&&t.x<=this.max.x&&t.y>=this.min.y&&t.y<=this.max.y&&t.z>=this.min.z&&t.z<=this.max.z}containsBox(t){return this.min.x<=t.min.x&&t.max.x<=this.max.x&&this.min.y<=t.min.y&&t.max.y<=this.max.y&&this.min.z<=t.min.z&&t.max.z<=this.max.z}getParameter(t,e){return e.set((t.x-this.min.x)/(this.max.x-this.min.x),(t.y-this.min.y)/(this.max.y-this.min.y),(t.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(t){return t.max.x>=this.min.x&&t.min.x<=this.max.x&&t.max.y>=this.min.y&&t.min.y<=this.max.y&&t.max.z>=this.min.z&&t.min.z<=this.max.z}intersectsSphere(t){return t.isEmpty()?!1:(this.clampPoint(t.center,Nn),Nn.distanceToSquared(t.center)<=t.radius*t.radius)}intersectsPlane(t){let e,n;return t.normal.x>0?(e=t.normal.x*this.min.x,n=t.normal.x*this.max.x):(e=t.normal.x*this.max.x,n=t.normal.x*this.min.x),t.normal.y>0?(e+=t.normal.y*this.min.y,n+=t.normal.y*this.max.y):(e+=t.normal.y*this.max.y,n+=t.normal.y*this.min.y),t.normal.z>0?(e+=t.normal.z*this.min.z,n+=t.normal.z*this.max.z):(e+=t.normal.z*this.max.z,n+=t.normal.z*this.min.z),e<=-t.constant&&n>=-t.constant}intersectsTriangle(t){if(this.isEmpty()||(this.getCenter(Ns),Lr.subVectors(this.max,Ns),is.subVectors(t.a,Ns),ss.subVectors(t.b,Ns),rs.subVectors(t.c,Ns),!jo(Yu,is,ss,rs,Lr)))return!1;mi.subVectors(ss,is),gi.subVectors(rs,ss),Ni.subVectors(is,rs);let e=[0,-mi.z,mi.y,0,-gi.z,gi.y,0,-Ni.z,Ni.y,mi.z,0,-mi.x,gi.z,0,-gi.x,Ni.z,0,-Ni.x,-mi.y,mi.x,0,-gi.y,gi.x,0,-Ni.y,Ni.x,0];return jo(e,is,ss,rs,Lr)?(Dr.crossVectors(mi,gi),e=[Dr.x,Dr.y,Dr.z],jo(e,is,ss,rs,Lr)):!1}clampPoint(t,e){return e.copy(t).clamp(this.min,this.max)}distanceToPoint(t){return this.clampPoint(t,Nn).distanceTo(t)}getBoundingSphere(t){return this.isEmpty()?t.makeEmpty():(this.getCenter(t.center),t.radius=this.getSize(Nn).length()*.5),t}intersect(t){return this.min.max(t.min),this.max.min(t.max),this.isEmpty()&&this.makeEmpty(),this}union(t){return this.min.min(t.min),this.max.max(t.max),this}applyMatrix4(t){return this.isEmpty()?this:(ii[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(t),ii[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(t),ii[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(t),ii[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(t),ii[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(t),ii[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(t),ii[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(t),ii[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(t),this.setFromPoints(ii),this)}translate(t){return this.min.add(t),this.max.add(t),this}equals(t){return t.min.equals(this.min)&&t.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(t){return this.min.fromArray(t.min),this.max.fromArray(t.max),this}},ii=[new J,new J,new J,new J,new J,new J,new J,new J],Nn=new J,Pr=new vi,is=new J,ss=new J,rs=new J,mi=new J,gi=new J,Ni=new J,Ns=new J,Lr=new J,Dr=new J,Ui=new J,Yu=[1,0,0,0,1,0,0,0,1];function jo(i,t,e,n,s){for(let r=0,a=i.length-3;r<=a;r+=3){Ui.fromArray(i,r);let o=s.x*Math.abs(Ui.x)+s.y*Math.abs(Ui.y)+s.z*Math.abs(Ui.z),c=t.dot(Ui),l=e.dot(Ui),h=n.dot(Ui);if(Math.max(-Math.max(c,l,h),Math.min(c,l,h))>o)return!1}return!0}var Ge=new J,Nr=new fe,Zu=0,Ye=class extends Yn{constructor(t,e,n=!1){if(super(),Array.isArray(t))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:Zu++}),this.name="",this.array=t,this.itemSize=e,this.count=t!==void 0?t.length/e:0,this.normalized=n,this.usage=Ah,this.updateRanges=[],this.gpuType=An,this.version=0,this._normalizationScale=t!==void 0?Gc(t):void 0}onUploadCallback(){}set needsUpdate(t){t===!0&&this.version++}setUsage(t){return this.usage=t,this}addUpdateRange(t,e){this.updateRanges.push({start:t,count:e})}clearUpdateRanges(){this.updateRanges.length=0}copy(t){return this.name=t.name,this.array=new t.array.constructor(t.array),this.itemSize=t.itemSize,this.count=t.count,this.normalized=t.normalized,this.usage=t.usage,this.gpuType=t.gpuType,this._normalizationScale=t._normalizationScale,this}copyAt(t,e,n){t*=this.itemSize,n*=e.itemSize;for(let s=0,r=this.itemSize;s<r;s++)this.array[t+s]=e.array[n+s];return this}copyArray(t){return this.array.set(t),this}applyMatrix3(t){if(this.itemSize===2)for(let e=0,n=this.count;e<n;e++)Nr.fromBufferAttribute(this,e),Nr.applyMatrix3(t),this.setXY(e,Nr.x,Nr.y);else if(this.itemSize===3)for(let e=0,n=this.count;e<n;e++)Ge.fromBufferAttribute(this,e),Ge.applyMatrix3(t),this.setXYZ(e,Ge.x,Ge.y,Ge.z);return this}applyMatrix4(t){for(let e=0,n=this.count;e<n;e++)Ge.fromBufferAttribute(this,e),Ge.applyMatrix4(t),this.setXYZ(e,Ge.x,Ge.y,Ge.z);return this}applyNormalMatrix(t){for(let e=0,n=this.count;e<n;e++)Ge.fromBufferAttribute(this,e),Ge.applyNormalMatrix(t),this.setXYZ(e,Ge.x,Ge.y,Ge.z);return this}transformDirection(t){for(let e=0,n=this.count;e<n;e++)Ge.fromBufferAttribute(this,e),Ge.transformDirection(t),this.setXYZ(e,Ge.x,Ge.y,Ge.z);return this}set(t,e=0){return this.array.set(t,e),this}getComponent(t,e){let n=this.array[t*this.itemSize+e];return this.normalized&&(n=this._denormalize(n)),n}setComponent(t,e,n){return this.normalized&&(n=this._normalize(n)),this.array[t*this.itemSize+e]=n,this}getX(t){let e=this.array[t*this.itemSize];return this.normalized&&(e=this._denormalize(e)),e}setX(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize]=e,this}getY(t){let e=this.array[t*this.itemSize+1];return this.normalized&&(e=this._denormalize(e)),e}setY(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+1]=e,this}getZ(t){let e=this.array[t*this.itemSize+2];return this.normalized&&(e=this._denormalize(e)),e}setZ(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+2]=e,this}getW(t){let e=this.array[t*this.itemSize+3];return this.normalized&&(e=this._denormalize(e)),e}setW(t,e){return this.normalized&&(e=this._normalize(e)),this.array[t*this.itemSize+3]=e,this}setXY(t,e,n){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n)),this.array[t+0]=e,this.array[t+1]=n,this}setXYZ(t,e,n,s){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n),s=this._normalize(s)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=s,this}setXYZW(t,e,n,s,r){return t*=this.itemSize,this.normalized&&(e=this._normalize(e),n=this._normalize(n),s=this._normalize(s),r=this._normalize(r)),this.array[t+0]=e,this.array[t+1]=n,this.array[t+2]=s,this.array[t+3]=r,this}onUpload(t){return this.onUploadCallback=t,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let t={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return t.name=this.name,t.usage=this.usage,t.gpuType=this.gpuType,t}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(t){let e=this._normalizationScale;return e!==void 0?Math.max(t/e,-1):Uu(t,this.array)}_normalize(t){let e=this._normalizationScale;return e!==void 0?Math.round(t*e):Fu(t,this.array)}};var Ws=class extends Ye{constructor(t,e,n){super(new Uint16Array(t),e,n)}};var qs=class extends Ye{constructor(t,e,n){super(new Uint32Array(t),e,n)}};var Ze=class extends Ye{constructor(t,e,n){super(new Float32Array(t),e,n)}},Ju=new vi,Us=new J,tc=new J,gs=class{constructor(t=new J,e=-1){this.isSphere=!0,this.center=t,this.radius=e}set(t,e){return this.center.copy(t),this.radius=e,this}setFromPoints(t,e){let n=this.center;e!==void 0?n.copy(e):Ju.setFromPoints(t).getCenter(n);let s=0;for(let r=0,a=t.length;r<a;r++)s=Math.max(s,n.distanceToSquared(t[r]));return this.radius=Math.sqrt(s),this}copy(t){return this.center.copy(t.center),this.radius=t.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(t){return this.radius>=0&&t.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(t){return t.distanceTo(this.center)-this.radius}intersectsSphere(t){if(this.isEmpty()||t.isEmpty())return!1;let e=this.radius+t.radius;return t.center.distanceToSquared(this.center)<=e*e}intersectsBox(t){return t.intersectsSphere(this)}intersectsPlane(t){return Math.abs(t.distanceToPoint(this.center))<=this.radius}clampPoint(t,e){let n=this.center.distanceToSquared(t);return e.copy(t),n>this.radius*this.radius&&(e.sub(this.center).normalize(),e.multiplyScalar(this.radius).add(this.center)),e}getBoundingBox(t){return this.isEmpty()?(t.makeEmpty(),t):(t.set(this.center,this.center),t.expandByScalar(this.radius),t)}applyMatrix4(t){return this.center.applyMatrix4(t),this.radius=this.radius*t.getMaxScaleOnAxis(),this}translate(t){return this.center.add(t),this}expandByPoint(t){if(this.isEmpty())return this.center.copy(t),this.radius=0,this;Us.subVectors(t,this.center);let e=Us.lengthSq();if(e>this.radius*this.radius){let n=Math.sqrt(e),s=(n-this.radius)*.5;this.center.addScaledVector(Us,s/n),this.radius+=s}return this}union(t){return t.isEmpty()?this:this.isEmpty()?(this.copy(t),this):(this.center.equals(t.center)===!0?this.radius=Math.max(this.radius,t.radius):(tc.subVectors(t.center,this.center).setLength(t.radius),this.expandByPoint(Us.copy(t.center).add(tc)),this.expandByPoint(Us.copy(t.center).sub(tc))),this)}equals(t){return t.center.equals(this.center)&&t.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(t){return this.radius=t.radius,this.center.fromArray(t.center),this}},$u=0,yn=new Ce,ec=new ln,as=new J,mn=new vi,Fs=new vi,Wn=new J,Ur=new J,Fr=new J,wn=class i extends Yn{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:$u++}),this.uuid=hr(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(t){return Array.isArray(t)?this.index=new(Pu(t)?qs:Ws)(t,1):this.index=t,this}setIndirect(t,e=0){return this.indirect=t,this.indirectOffset=e,this}getIndirect(){return this.indirect}getAttribute(t){return this.attributes[t]}setAttribute(t,e){return this.attributes[t]=e,this}deleteAttribute(t){return delete this.attributes[t],this}hasAttribute(t){return this.attributes[t]!==void 0}addGroup(t,e,n=0){this.groups.push({start:t,count:e,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(t,e){this.drawRange.start=t,this.drawRange.count=e}applyMatrix4(t){let e=this.attributes.position;e!==void 0&&(e.applyMatrix4(t),e.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new ie().getNormalMatrix(t);n.applyNormalMatrix(r),n.needsUpdate=!0}let s=this.attributes.tangent;return s!==void 0&&(s.transformDirection(t),s.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(t){return yn.makeRotationFromQuaternion(t),this.applyMatrix4(yn),this}rotateX(t){return yn.makeRotationX(t),this.applyMatrix4(yn),this}rotateY(t){return yn.makeRotationY(t),this.applyMatrix4(yn),this}rotateZ(t){return yn.makeRotationZ(t),this.applyMatrix4(yn),this}translate(t,e,n){return yn.makeTranslation(t,e,n),this.applyMatrix4(yn),this}scale(t,e,n){return yn.makeScale(t,e,n),this.applyMatrix4(yn),this}lookAt(t){return ec.lookAt(t),ec.updateMatrix(),this.applyMatrix4(ec.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(as).negate(),this.translate(as.x,as.y,as.z),this}setFromPoints(t){let e=this.getAttribute("position");if(e===void 0){let n=[];for(let s=0,r=t.length;s<r;s++){let a=t[s];n.push(a.x,a.y,a.z||0)}this.setAttribute("position",new Ze(n,3))}else{let n=Math.min(t.length,e.count);for(let s=0;s<n;s++){let r=t[s];e.setXYZ(s,r.x,r.y,r.z||0)}t.length>e.count&&ee("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),e.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new vi);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){Qt("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new J(-1/0,-1/0,-1/0),new J(1/0,1/0,1/0));return}if(t!==void 0){if(this.boundingBox.setFromBufferAttribute(t),e)for(let n=0,s=e.length;n<s;n++){let r=e[n];mn.setFromBufferAttribute(r),this.morphTargetsRelative?(Ur.addVectors(this.boundingBox.min,mn.min),Fr.addVectors(this.boundingBox.max,mn.max),this.boundingBox.expandByPoint(Ur),this.boundingBox.expandByPoint(Fr)):(this.boundingBox.expandByPoint(mn.min),this.boundingBox.expandByPoint(mn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&Qt('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new gs);let t=this.attributes.position,e=this.morphAttributes.position;if(t&&t.isGLBufferAttribute){Qt("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new J,1/0);return}if(t){let n=this.boundingSphere.center;if(mn.setFromBufferAttribute(t),e)for(let r=0,a=e.length;r<a;r++){let o=e[r];Fs.setFromBufferAttribute(o),this.morphTargetsRelative?(Ur.addVectors(mn.min,Fs.min),Fr.addVectors(mn.max,Fs.max),mn.expandByPoint(Ur),mn.expandByPoint(Fr)):(mn.expandByPoint(Fs.min),mn.expandByPoint(Fs.max))}mn.getCenter(n);let s=0;for(let r=0,a=t.count;r<a;r++)Wn.fromBufferAttribute(t,r),s=Math.max(s,n.distanceToSquared(Wn));if(e)for(let r=0,a=e.length;r<a;r++){let o=e[r],c=this.morphTargetsRelative;for(let l=0,h=o.count;l<h;l++)Wn.fromBufferAttribute(o,l),c&&(as.fromBufferAttribute(t,l),Wn.add(as)),s=Math.max(s,n.distanceToSquared(Wn))}this.boundingSphere.radius=Math.sqrt(s),isNaN(this.boundingSphere.radius)&&Qt('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let t=this.index,e=this.attributes;if(t===null||e.position===void 0||e.normal===void 0||e.uv===void 0){Qt("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=e.position,s=e.normal,r=e.uv,a=this.getAttribute("tangent");(a===void 0||a.count!==n.count)&&(a=new Ye(new Float32Array(4*n.count),4),this.setAttribute("tangent",a));let o=[],c=[],l=new Uint8Array(n.count);for(let V=0;V<n.count;V++)o[V]=new J,c[V]=new J;let h=new J,d=new J,u=new J,m=new fe,g=new fe,x=new fe,p=new J,f=new J;function M(V,B,F){l[V]=l[B]=l[F]=1,h.fromBufferAttribute(n,V),d.fromBufferAttribute(n,B),u.fromBufferAttribute(n,F),m.fromBufferAttribute(r,V),g.fromBufferAttribute(r,B),x.fromBufferAttribute(r,F),d.sub(h),u.sub(h),g.sub(m),x.sub(m);let P=1/(g.x*x.y-x.x*g.y);isFinite(P)&&(p.copy(d).multiplyScalar(x.y).addScaledVector(u,-g.y).multiplyScalar(P),f.copy(u).multiplyScalar(g.x).addScaledVector(d,-x.x).multiplyScalar(P),o[V].add(p),o[B].add(p),o[F].add(p),c[V].add(f),c[B].add(f),c[F].add(f))}let A=this.groups;A.length===0&&(A=[{start:0,count:t.count}]);for(let V=0,B=A.length;V<B;++V){let F=A[V],P=F.start,S=F.count;for(let w=P,R=Math.min(t.count,P+S);w<R;w+=3)M(t.getX(w+0),t.getX(w+1),t.getX(w+2))}let y=new J,C=new J,T=new J,_=new J;function E(V){T.fromBufferAttribute(s,V),_.copy(T);let B=o[V];y.copy(B),y.sub(T.multiplyScalar(T.dot(B))).normalize(),y.lengthSq()===0&&(Math.abs(_.x)<.9?y.set(1,0,0):y.set(0,1,0),y.crossVectors(_,y).normalize()),C.crossVectors(_,B);let P=C.dot(c[V])<0?-1:1;a.setXYZW(V,y.x,y.y,y.z,P)}for(let V=0,B=n.count;V<B;++V)l[V]&&E(V);this._transformed=!0}computeVertexNormals(){let t=this.index,e=this.getAttribute("position");if(e!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==e.count)n=new Ye(new Float32Array(e.count*3),3),this.setAttribute("normal",n);else for(let u=0,m=n.count;u<m;u++)n.setXYZ(u,0,0,0);let s=new J,r=new J,a=new J,o=new J,c=new J,l=new J,h=new J,d=new J;if(t)for(let u=0,m=t.count;u<m;u+=3){let g=t.getX(u+0),x=t.getX(u+1),p=t.getX(u+2);s.fromBufferAttribute(e,g),r.fromBufferAttribute(e,x),a.fromBufferAttribute(e,p),h.subVectors(a,r),d.subVectors(s,r),h.cross(d),o.fromBufferAttribute(n,g),c.fromBufferAttribute(n,x),l.fromBufferAttribute(n,p),o.add(h),c.add(h),l.add(h),n.setXYZ(g,o.x,o.y,o.z),n.setXYZ(x,c.x,c.y,c.z),n.setXYZ(p,l.x,l.y,l.z)}else for(let u=0,m=e.count;u<m;u+=3)s.fromBufferAttribute(e,u+0),r.fromBufferAttribute(e,u+1),a.fromBufferAttribute(e,u+2),h.subVectors(a,r),d.subVectors(s,r),h.cross(d),n.setXYZ(u+0,h.x,h.y,h.z),n.setXYZ(u+1,h.x,h.y,h.z),n.setXYZ(u+2,h.x,h.y,h.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let t=this.attributes.normal;for(let e=0,n=t.count;e<n;e++)Wn.fromBufferAttribute(t,e),Wn.normalize(),t.setXYZ(e,Wn.x,Wn.y,Wn.z)}toNonIndexed(){function t(o,c){let l=o.array,h=o.itemSize,d=o.normalized,u=new l.constructor(c.length*h),m=0,g=0;for(let x=0,p=c.length;x<p;x++){o.isInterleavedBufferAttribute?m=c[x]*o.data.stride+o.offset:m=c[x]*h;for(let f=0;f<h;f++)u[g++]=l[m++]}return new Ye(u,h,d)}if(this.index===null)return ee("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let e=new i,n=this.index.array,s=this.attributes;for(let o in s){let c=s[o],l=t(c,n);e.setAttribute(o,l)}let r=this.morphAttributes;for(let o in r){let c=[],l=r[o];for(let h=0,d=l.length;h<d;h++){let u=l[h],m=t(u,n);c.push(m)}e.morphAttributes[o]=c}e.morphTargetsRelative=this.morphTargetsRelative;let a=this.groups;for(let o=0,c=a.length;o<c;o++){let l=a[o];e.addGroup(l.start,l.count,l.materialIndex)}return e}toJSON(){let t={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(t.uuid=this.uuid,t.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,t.name=this.name,Object.keys(this.userData).length>0&&(t.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let c=this.parameters;for(let l in c)c[l]!==void 0&&(t[l]=c[l]);return t}t.data={attributes:{}};let e=this.index;e!==null&&(t.data.index={type:e.array.constructor.name,array:Array.prototype.slice.call(e.array)});let n=this.attributes;for(let c in n){let l=n[c];t.data.attributes[c]=l.toJSON(t.data)}let s={},r=!1;for(let c in this.morphAttributes){let l=this.morphAttributes[c],h=[];for(let d=0,u=l.length;d<u;d++){let m=l[d];h.push(m.toJSON(t.data))}h.length>0&&(s[c]=h,r=!0)}r&&(t.data.morphAttributes=s,t.data.morphTargetsRelative=this.morphTargetsRelative);let a=this.groups;a.length>0&&(t.data.groups=JSON.parse(JSON.stringify(a)));let o=this.boundingSphere;return o!==null&&(t.data.boundingSphere=o.toJSON()),t}clone(){return new this.constructor().copy(this)}copy(t){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let e={};this.name=t.name;let n=t.index;n!==null&&this.setIndex(n.clone());let s=t.attributes;for(let l in s){let h=s[l];this.setAttribute(l,h.clone(e))}let r=t.morphAttributes;for(let l in r){let h=[],d=r[l];for(let u=0,m=d.length;u<m;u++)h.push(d[u].clone(e));this.morphAttributes[l]=h}this.morphTargetsRelative=t.morphTargetsRelative;let a=t.groups;for(let l=0,h=a.length;l<h;l++){let d=a[l];this.addGroup(d.start,d.count,d.materialIndex)}let o=t.boundingBox;o!==null&&(this.boundingBox=o.clone());let c=t.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=t.drawRange.start,this.drawRange.count=t.drawRange.count,this.userData=t.userData,this._transformed=t._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}};var nc=new J,Ku=new J,Qu=new ie,Un=class{constructor(t=new J(1,0,0),e=0){this.isPlane=!0,this.normal=t,this.constant=e}set(t,e){return this.normal.copy(t),this.constant=e,this}setComponents(t,e,n,s){return this.normal.set(t,e,n),this.constant=s,this}setFromNormalAndCoplanarPoint(t,e){return this.normal.copy(t),this.constant=-e.dot(this.normal),this}setFromCoplanarPoints(t,e,n){let s=nc.subVectors(n,e).cross(Ku.subVectors(t,e)).normalize();return this.setFromNormalAndCoplanarPoint(s,t),this}copy(t){return this.normal.copy(t.normal),this.constant=t.constant,this}normalize(){let t=1/this.normal.length();return this.normal.multiplyScalar(t),this.constant*=t,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(t){return this.normal.dot(t)+this.constant}distanceToSphere(t){return this.distanceToPoint(t.center)-t.radius}projectPoint(t,e){return e.copy(t).addScaledVector(this.normal,-this.distanceToPoint(t))}intersectLine(t,e,n=!0){let s=t.delta(nc),r=this.normal.dot(s);if(r===0)return this.distanceToPoint(t.start)===0?e.copy(t.start):null;let a=-(t.start.dot(this.normal)+this.constant)/r;return n===!0&&(a<0||a>1)?null:e.copy(t.start).addScaledVector(s,a)}intersectsLine(t){let e=this.distanceToPoint(t.start),n=this.distanceToPoint(t.end);return e<0&&n>0||n<0&&e>0}intersectsBox(t){return t.intersectsPlane(this)}intersectsSphere(t){return t.intersectsPlane(this)}coplanarPoint(t){return t.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(t,e){let n=e||Qu.getNormalMatrix(t),s=this.coplanarPoint(nc).applyMatrix4(t),r=this.normal.applyMatrix3(n).normalize();return this.constant=-s.dot(r),this}translate(t){return this.constant-=t.dot(this.normal),this}equals(t){return t.normal.equals(this.normal)&&t.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(t){return this.normal.fromArray(t.normal),this.constant=t.constant,this}},ju=0,Mi=class extends Yn{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:ju++}),this.uuid=hr(),this.name="",this.type="Material",this.blending=ys,this.side=On,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=_c,this.blendDst=xc,this.blendEquation=Vi,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new se(0,0,0),this.blendAlpha=0,this.depthFunc=us,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=Mh,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=ea,this.stencilZFail=ea,this.stencilZPass=ea,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(t){this._alphaTest>0!=t>0&&this.version++,this._alphaTest=t}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(t){if(t!==void 0)for(let e in t){let n=t[e];if(n===void 0){ee(`Material: parameter '${e}' has value of undefined.`);continue}let s=this[e];if(s===void 0){ee(`Material: '${e}' is not a property of THREE.${this.type}.`);continue}s&&s.isColor?s.set(n):s&&s.isVector2&&n&&n.isVector2||s&&s.isEuler&&n&&n.isEuler||s&&s.isVector3&&n&&n.isVector3?s.copy(n):this[e]=n}}toJSON(t){let e=t===void 0||typeof t=="string";e&&(t={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(t).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(t).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(t).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(t).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(t).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(t).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(t).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(t).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(t).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(t).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(t).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(t).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(t).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(t).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(t).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(t).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(t).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(t).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(t).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(t).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(t).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(t).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(t).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(t).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(t).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(t).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(t).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function s(r){let a=[];for(let o in r){let c=r[o];delete c.metadata,a.push(c)}return a}if(e){let r=s(t.textures),a=s(t.images);r.length>0&&(n.textures=r),a.length>0&&(n.images=a)}return n}fromJSON(t,e){if(t.uuid!==void 0&&(this.uuid=t.uuid),t.name!==void 0&&(this.name=t.name),t.color!==void 0&&this.color!==void 0&&this.color.setHex(t.color),t.roughness!==void 0&&(this.roughness=t.roughness),t.metalness!==void 0&&(this.metalness=t.metalness),t.sheen!==void 0&&(this.sheen=t.sheen),t.sheenColor!==void 0&&(this.sheenColor=new se().setHex(t.sheenColor)),t.sheenRoughness!==void 0&&(this.sheenRoughness=t.sheenRoughness),t.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(t.emissive),t.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(t.specular),t.specularIntensity!==void 0&&(this.specularIntensity=t.specularIntensity),t.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(t.specularColor),t.shininess!==void 0&&(this.shininess=t.shininess),t.clearcoat!==void 0&&(this.clearcoat=t.clearcoat),t.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=t.clearcoatRoughness),t.diffuseRoughness!==void 0&&(this.diffuseRoughness=t.diffuseRoughness),t.dispersion!==void 0&&(this.dispersion=t.dispersion),t.retroreflectivity!==void 0&&(this.retroreflectivity=t.retroreflectivity),t.iridescence!==void 0&&(this.iridescence=t.iridescence),t.iridescenceIOR!==void 0&&(this.iridescenceIOR=t.iridescenceIOR),t.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=t.iridescenceThicknessMinimum),t.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=t.iridescenceThicknessMaximum),t.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=t.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=t.iridescenceThicknessRange[1]),t.transmission!==void 0&&(this.transmission=t.transmission),t.thickness!==void 0&&(this.thickness=t.thickness),t.attenuationDistance!==void 0&&(this.attenuationDistance=t.attenuationDistance===null?1/0:t.attenuationDistance),t.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(t.attenuationColor),t.anisotropy!==void 0&&(this.anisotropy=t.anisotropy),t.anisotropyRotation!==void 0&&(this.anisotropyRotation=t.anisotropyRotation),t.fog!==void 0&&(this.fog=t.fog),t.flatShading!==void 0&&(this.flatShading=t.flatShading),t.blending!==void 0&&(this.blending=t.blending),t.combine!==void 0&&(this.combine=t.combine),t.side!==void 0&&(this.side=t.side),t.shadowSide!==void 0&&(this.shadowSide=t.shadowSide),t.opacity!==void 0&&(this.opacity=t.opacity),t.transparent!==void 0&&(this.transparent=t.transparent),t.alphaTest!==void 0&&(this.alphaTest=t.alphaTest),t.alphaHash!==void 0&&(this.alphaHash=t.alphaHash),t.depthFunc!==void 0&&(this.depthFunc=t.depthFunc),t.depthTest!==void 0&&(this.depthTest=t.depthTest),t.depthWrite!==void 0&&(this.depthWrite=t.depthWrite),t.colorWrite!==void 0&&(this.colorWrite=t.colorWrite),t.clippingPlanes!==void 0&&(this.clippingPlanes=t.clippingPlanes.map(n=>new Un().fromJSON(n))),t.clipIntersection!==void 0&&(this.clipIntersection=t.clipIntersection),t.clipShadows!==void 0&&(this.clipShadows=t.clipShadows),t.depthPacking!==void 0&&(this.depthPacking=t.depthPacking),t.blendSrc!==void 0&&(this.blendSrc=t.blendSrc),t.blendDst!==void 0&&(this.blendDst=t.blendDst),t.blendEquation!==void 0&&(this.blendEquation=t.blendEquation),t.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=t.blendSrcAlpha),t.blendDstAlpha!==void 0&&(this.blendDstAlpha=t.blendDstAlpha),t.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=t.blendEquationAlpha),t.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(t.blendColor),t.blendAlpha!==void 0&&(this.blendAlpha=t.blendAlpha),t.stencilWriteMask!==void 0&&(this.stencilWriteMask=t.stencilWriteMask),t.stencilFunc!==void 0&&(this.stencilFunc=t.stencilFunc),t.stencilRef!==void 0&&(this.stencilRef=t.stencilRef),t.stencilFuncMask!==void 0&&(this.stencilFuncMask=t.stencilFuncMask),t.stencilFail!==void 0&&(this.stencilFail=t.stencilFail),t.stencilZFail!==void 0&&(this.stencilZFail=t.stencilZFail),t.stencilZPass!==void 0&&(this.stencilZPass=t.stencilZPass),t.stencilWrite!==void 0&&(this.stencilWrite=t.stencilWrite),t.wireframe!==void 0&&(this.wireframe=t.wireframe),t.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=t.wireframeLinewidth),t.wireframeLinecap!==void 0&&(this.wireframeLinecap=t.wireframeLinecap),t.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=t.wireframeLinejoin),t.rotation!==void 0&&(this.rotation=t.rotation),t.linewidth!==void 0&&(this.linewidth=t.linewidth),t.linecap!==void 0&&(this.linecap=t.linecap),t.linejoin!==void 0&&(this.linejoin=t.linejoin),t.dashSize!==void 0&&(this.dashSize=t.dashSize),t.gapSize!==void 0&&(this.gapSize=t.gapSize),t.scale!==void 0&&(this.scale=t.scale),t.polygonOffset!==void 0&&(this.polygonOffset=t.polygonOffset),t.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=t.polygonOffsetFactor),t.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=t.polygonOffsetUnits),t.dithering!==void 0&&(this.dithering=t.dithering),t.alphaToCoverage!==void 0&&(this.alphaToCoverage=t.alphaToCoverage),t.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=t.premultipliedAlpha),t.forceSinglePass!==void 0&&(this.forceSinglePass=t.forceSinglePass),t.allowOverride!==void 0&&(this.allowOverride=t.allowOverride),t.visible!==void 0&&(this.visible=t.visible),t.toneMapped!==void 0&&(this.toneMapped=t.toneMapped),t.userData!==void 0&&(this.userData=t.userData),t.vertexColors!==void 0&&(typeof t.vertexColors=="number"?this.vertexColors=t.vertexColors>0:this.vertexColors=t.vertexColors),t.size!==void 0&&(this.size=t.size),t.sizeAttenuation!==void 0&&(this.sizeAttenuation=t.sizeAttenuation),t.map!==void 0&&(this.map=e[t.map]||null),t.matcap!==void 0&&(this.matcap=e[t.matcap]||null),t.alphaMap!==void 0&&(this.alphaMap=e[t.alphaMap]||null),t.bumpMap!==void 0&&(this.bumpMap=e[t.bumpMap]||null),t.bumpScale!==void 0&&(this.bumpScale=t.bumpScale),t.normalMap!==void 0&&(this.normalMap=e[t.normalMap]||null),t.normalMapType!==void 0&&(this.normalMapType=t.normalMapType),t.normalScale!==void 0){let n=t.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new fe().fromArray(n)}return t.displacementMap!==void 0&&(this.displacementMap=e[t.displacementMap]||null),t.displacementScale!==void 0&&(this.displacementScale=t.displacementScale),t.displacementBias!==void 0&&(this.displacementBias=t.displacementBias),t.roughnessMap!==void 0&&(this.roughnessMap=e[t.roughnessMap]||null),t.metalnessMap!==void 0&&(this.metalnessMap=e[t.metalnessMap]||null),t.emissiveMap!==void 0&&(this.emissiveMap=e[t.emissiveMap]||null),t.emissiveIntensity!==void 0&&(this.emissiveIntensity=t.emissiveIntensity),t.specularMap!==void 0&&(this.specularMap=e[t.specularMap]||null),t.specularIntensityMap!==void 0&&(this.specularIntensityMap=e[t.specularIntensityMap]||null),t.specularColorMap!==void 0&&(this.specularColorMap=e[t.specularColorMap]||null),t.envMap!==void 0&&(this.envMap=e[t.envMap]||null),t.envMapRotation!==void 0&&this.envMapRotation.fromArray(t.envMapRotation),t.envMapIntensity!==void 0&&(this.envMapIntensity=t.envMapIntensity),t.reflectivity!==void 0&&(this.reflectivity=t.reflectivity),t.refractionRatio!==void 0&&(this.refractionRatio=t.refractionRatio),t.lightMap!==void 0&&(this.lightMap=e[t.lightMap]||null),t.lightMapIntensity!==void 0&&(this.lightMapIntensity=t.lightMapIntensity),t.aoMap!==void 0&&(this.aoMap=e[t.aoMap]||null),t.aoMapIntensity!==void 0&&(this.aoMapIntensity=t.aoMapIntensity),t.gradientMap!==void 0&&(this.gradientMap=e[t.gradientMap]||null),t.clearcoatMap!==void 0&&(this.clearcoatMap=e[t.clearcoatMap]||null),t.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=e[t.clearcoatRoughnessMap]||null),t.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=e[t.clearcoatNormalMap]||null),t.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new fe().fromArray(t.clearcoatNormalScale)),t.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=e[t.diffuseRoughnessMap]||null),t.iridescenceMap!==void 0&&(this.iridescenceMap=e[t.iridescenceMap]||null),t.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=e[t.iridescenceThicknessMap]||null),t.transmissionMap!==void 0&&(this.transmissionMap=e[t.transmissionMap]||null),t.thicknessMap!==void 0&&(this.thicknessMap=e[t.thicknessMap]||null),t.anisotropyMap!==void 0&&(this.anisotropyMap=e[t.anisotropyMap]||null),t.sheenColorMap!==void 0&&(this.sheenColorMap=e[t.sheenColorMap]||null),t.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=e[t.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(t){this.name=t.name,this.blending=t.blending,this.side=t.side,this.vertexColors=t.vertexColors,this.opacity=t.opacity,this.transparent=t.transparent,this.blendSrc=t.blendSrc,this.blendDst=t.blendDst,this.blendEquation=t.blendEquation,this.blendSrcAlpha=t.blendSrcAlpha,this.blendDstAlpha=t.blendDstAlpha,this.blendEquationAlpha=t.blendEquationAlpha,this.blendColor.copy(t.blendColor),this.blendAlpha=t.blendAlpha,this.depthFunc=t.depthFunc,this.depthTest=t.depthTest,this.depthWrite=t.depthWrite,this.stencilWriteMask=t.stencilWriteMask,this.stencilFunc=t.stencilFunc,this.stencilRef=t.stencilRef,this.stencilFuncMask=t.stencilFuncMask,this.stencilFail=t.stencilFail,this.stencilZFail=t.stencilZFail,this.stencilZPass=t.stencilZPass,this.stencilWrite=t.stencilWrite;let e=t.clippingPlanes,n=null;if(e!==null){let s=e.length;n=new Array(s);for(let r=0;r!==s;++r)n[r]=e[r].clone()}return this.clippingPlanes=n,this.clipIntersection=t.clipIntersection,this.clipShadows=t.clipShadows,this.shadowSide=t.shadowSide,this.colorWrite=t.colorWrite,this.precision=t.precision,this.polygonOffset=t.polygonOffset,this.polygonOffsetFactor=t.polygonOffsetFactor,this.polygonOffsetUnits=t.polygonOffsetUnits,this.dithering=t.dithering,this.alphaTest=t.alphaTest,this.alphaHash=t.alphaHash,this.alphaToCoverage=t.alphaToCoverage,this.premultipliedAlpha=t.premultipliedAlpha,this.forceSinglePass=t.forceSinglePass,this.allowOverride=t.allowOverride,this.visible=t.visible,this.toneMapped=t.toneMapped,this.userData=JSON.parse(JSON.stringify(t.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(t){t===!0&&this.version++}};var si=new J,ic=new J,Or=new J,Br=new J,ma=class{constructor(t=new J,e=new J(0,0,-1)){this.origin=t,this.direction=e}set(t,e){return this.origin.copy(t),this.direction.copy(e),this}copy(t){return this.origin.copy(t.origin),this.direction.copy(t.direction),this}at(t,e){return e.copy(this.origin).addScaledVector(this.direction,t)}lookAt(t){return this.direction.copy(t).sub(this.origin).normalize(),this}recast(t){return this.origin.copy(this.at(t,si)),this}closestPointToPoint(t,e){e.subVectors(t,this.origin);let n=e.dot(this.direction);return n<0?e.copy(this.origin):e.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(t){return Math.sqrt(this.distanceSqToPoint(t))}distanceSqToPoint(t){let e=si.subVectors(t,this.origin).dot(this.direction);return e<0?this.origin.distanceToSquared(t):(si.copy(this.origin).addScaledVector(this.direction,e),si.distanceToSquared(t))}distanceSqToSegment(t,e,n,s){ic.copy(t).add(e).multiplyScalar(.5),Or.copy(e).sub(t).normalize(),Br.copy(this.origin).sub(ic);let r=t.distanceTo(e)*.5,a=-this.direction.dot(Or),o=Br.dot(this.direction),c=-Br.dot(Or),l=Br.lengthSq(),h=Math.abs(1-a*a),d,u,m,g;if(h>0)if(d=a*c-o,u=a*o-c,g=r*h,d>=0)if(u>=-g)if(u<=g){let x=1/h;d*=x,u*=x,m=d*(d+a*u+2*o)+u*(a*d+u+2*c)+l}else u=r,d=Math.max(0,-(a*u+o)),m=-d*d+u*(u+2*c)+l;else u=-r,d=Math.max(0,-(a*u+o)),m=-d*d+u*(u+2*c)+l;else u<=-g?(d=Math.max(0,-(-a*r+o)),u=d>0?-r:Math.min(Math.max(-r,-c),r),m=-d*d+u*(u+2*c)+l):u<=g?(d=0,u=Math.min(Math.max(-r,-c),r),m=u*(u+2*c)+l):(d=Math.max(0,-(a*r+o)),u=d>0?r:Math.min(Math.max(-r,-c),r),m=-d*d+u*(u+2*c)+l);else u=a>0?-r:r,d=Math.max(0,-(a*u+o)),m=-d*d+u*(u+2*c)+l;return n&&n.copy(this.origin).addScaledVector(this.direction,d),s&&s.copy(ic).addScaledVector(Or,u),m}intersectSphere(t,e){if(t.radius<0)return null;si.subVectors(t.center,this.origin);let n=si.dot(this.direction),s=si.dot(si)-n*n,r=t.radius*t.radius;if(s>r)return null;let a=Math.sqrt(r-s),o=n-a,c=n+a;return c<0?null:o<0?this.at(c,e):this.at(o,e)}intersectsSphere(t){return t.radius<0?!1:this.distanceSqToPoint(t.center)<=t.radius*t.radius}distanceToPlane(t){let e=t.normal.dot(this.direction);if(e===0)return t.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(t.normal)+t.constant)/e;return n>=0?n:null}intersectPlane(t,e){let n=this.distanceToPlane(t);return n===null?null:this.at(n,e)}intersectsPlane(t){let e=t.distanceToPoint(this.origin);return e===0||t.normal.dot(this.direction)*e<0}intersectBox(t,e){let n,s,r,a,o,c,l=1/this.direction.x,h=1/this.direction.y,d=1/this.direction.z,u=this.origin;return l>=0?(n=(t.min.x-u.x)*l,s=(t.max.x-u.x)*l):(n=(t.max.x-u.x)*l,s=(t.min.x-u.x)*l),h>=0?(r=(t.min.y-u.y)*h,a=(t.max.y-u.y)*h):(r=(t.max.y-u.y)*h,a=(t.min.y-u.y)*h),n>a||r>s||((r>n||isNaN(n))&&(n=r),(a<s||isNaN(s))&&(s=a),d>=0?(o=(t.min.z-u.z)*d,c=(t.max.z-u.z)*d):(o=(t.max.z-u.z)*d,c=(t.min.z-u.z)*d),n>c||o>s)||((o>n||n!==n)&&(n=o),(c<s||s!==s)&&(s=c),s<0)?null:this.at(n>=0?n:s,e)}intersectsBox(t){return this.intersectBox(t,si)!==null}intersectTriangle(t,e,n,s,r){let a=this.origin,o=this.direction,c=o.x,l=o.y,h=o.z,d=t.x-a.x,u=t.y-a.y,m=t.z-a.z,g=e.x-a.x,x=e.y-a.y,p=e.z-a.z,f=n.x-a.x,M=n.y-a.y,A=n.z-a.z,y=Math.abs(c),C=Math.abs(l),T=Math.abs(h),_,E,V,B,F,P,S,w,R,L,O,k;if(y>=C&&y>=T?(V=c,P=d,R=g,k=f,c>=0?(_=l,E=h,B=u,F=m,S=x,w=p,L=M,O=A):(_=h,E=l,B=m,F=u,S=p,w=x,L=A,O=M)):C>=T?(V=l,P=u,R=x,k=M,l>=0?(_=h,E=c,B=m,F=d,S=p,w=g,L=A,O=f):(_=c,E=h,B=d,F=m,S=g,w=p,L=f,O=A)):(V=h,P=m,R=p,k=A,h>=0?(_=c,E=l,B=d,F=u,S=g,w=x,L=f,O=M):(_=l,E=c,B=u,F=d,S=x,w=g,L=M,O=f)),V===0)return null;let N=_/V,z=E/V,Y=1/V,j=B-N*P,dt=F-z*P,U=S-N*R,W=w-z*R,q=L-N*k,et=O-z*k,nt=q*W-et*U,ot=j*et-dt*q,ct=U*dt-W*j;if(s){if(nt<0||ot<0||ct<0)return null}else if((nt<0||ot<0||ct<0)&&(nt>0||ot>0||ct>0))return null;let ht=nt+ot+ct;if(ht===0)return null;let gt=Y*(nt*P+ot*R+ct*k);return(ht>0?gt<0:gt>0)?null:this.at(gt/ht,r)}applyMatrix4(t){return this.origin.applyMatrix4(t),this.direction.transformDirection(t),this}equals(t){return t.origin.equals(this.origin)&&t.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Bi=class extends Mi{constructor(t){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new se(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new cn,this.combine=vc,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.color.copy(t.color),this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.specularMap=t.specularMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.combine=t.combine,this.reflectivity=t.reflectivity,this.refractionRatio=t.refractionRatio,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.fog=t.fog,this}},Nl=new Ce,Fi=new ma,zr=new gs,Ul=new J,Gr=new J,kr=new J,Vr=new J,Fl=new J,Ol=new J,Bl=new J,Hr=new fe,Wr=new fe,qr=new fe,sc=new Re,Xr=new Re,zl=new J,Yr=new J,ne=class extends ln{constructor(t=new wn,e=new Bi){super(),this.isMesh=!0,this.type="Mesh",this.geometry=t,this.material=e,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(t,e){return super.copy(t,e),t.morphTargetInfluences!==void 0?this.morphTargetInfluences=t.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,t.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},t.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(t.material)?t.material.slice():t.material,this.geometry=t.geometry,this.count=t.count,this}updateMorphTargets(){let e=this.geometry.morphAttributes,n=Object.keys(e);if(n.length>0){let s=e[n[0]];if(s!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,a=s.length;r<a;r++){let o=s[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(t,e){return this.getVertexAttribute("position",t,e)}getVertexAttribute(t,e,n){let s=this.geometry,r=s.attributes[t],a=s.morphAttributes[t],o=s.morphTargetsRelative;n.fromBufferAttribute(r,e);let c=this.morphTargetInfluences;if(a&&c){Xr.setScalar(0);for(let l=0,h=a.length;l<h;l++){let d=c[l];d!==0&&(sc.fromBufferAttribute(a[l],e),o?Xr.addScaledVector(sc,d):Xr.addScaledVector(sc.sub(n),d))}n.add(Xr)}return n}intersectsFrustum(t){return t.intersectsObject(this)}raycast(t,e){let n=this.geometry,s=this.material,r=this.matrixWorld;s!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),zr.copy(n.boundingSphere),zr.applyMatrix4(r),Fi.copy(t.ray).recast(t.near),!(zr.containsPoint(Fi.origin)===!1&&(Fi.intersectSphere(zr,Ul)===null||Fi.origin.distanceToSquared(Ul)>(t.far-t.near)**2))&&(Nl.copy(r).invert(),Fi.copy(t.ray).applyMatrix4(Nl),!(n.boundingBox!==null&&Fi.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(t,e,Fi)))}_computeIntersections(t,e,n){let s,r=this.geometry,a=this.material,o=r.index,c=r.attributes.position,l=r.attributes.uv,h=r.attributes.uv1,d=r.attributes.normal,u=r.groups,m=r.drawRange;if(o!==null)if(Array.isArray(a))for(let g=0,x=u.length;g<x;g++){let p=u[g],f=a[p.materialIndex],M=Math.max(p.start,m.start),A=Math.min(o.count,Math.min(p.start+p.count,m.start+m.count));for(let y=M,C=A;y<C;y+=3){let T=o.getX(y),_=o.getX(y+1),E=o.getX(y+2);s=Zr(this,f,t,n,l,h,d,T,_,E),s&&(s.faceIndex=Math.floor(y/3),s.face.materialIndex=p.materialIndex,e.push(s))}}else{let g=Math.max(0,m.start),x=Math.min(o.count,m.start+m.count);for(let p=g,f=x;p<f;p+=3){let M=o.getX(p),A=o.getX(p+1),y=o.getX(p+2);s=Zr(this,a,t,n,l,h,d,M,A,y),s&&(s.faceIndex=Math.floor(p/3),e.push(s))}}else if(c!==void 0)if(Array.isArray(a))for(let g=0,x=u.length;g<x;g++){let p=u[g],f=a[p.materialIndex],M=Math.max(p.start,m.start),A=Math.min(c.count,Math.min(p.start+p.count,m.start+m.count));for(let y=M,C=A;y<C;y+=3){let T=y,_=y+1,E=y+2;s=Zr(this,f,t,n,l,h,d,T,_,E),s&&(s.faceIndex=Math.floor(y/3),s.face.materialIndex=p.materialIndex,e.push(s))}}else{let g=Math.max(0,m.start),x=Math.min(c.count,m.start+m.count);for(let p=g,f=x;p<f;p+=3){let M=p,A=p+1,y=p+2;s=Zr(this,a,t,n,l,h,d,M,A,y),s&&(s.faceIndex=Math.floor(p/3),e.push(s))}}}};function tf(i,t,e,n,s,r,a,o){let c;if(t.side===Je?c=n.intersectTriangle(a,r,s,!0,o):c=n.intersectTriangle(s,r,a,t.side===On,o),c===null)return null;Yr.copy(o),Yr.applyMatrix4(i.matrixWorld);let l=e.ray.origin.distanceTo(Yr);return l<e.near||l>e.far?null:{distance:l,point:Yr.clone(),object:i}}function Zr(i,t,e,n,s,r,a,o,c,l){i.getVertexAttribute("position",o,Gr),i.getVertexAttribute("position",c,kr),i.getVertexAttribute("position",l,Vr);let h=tf(i,t,e,n,Gr,kr,Vr,zl);if(h){let d=new J;Hs.getBarycoord(zl,Gr,kr,Vr,d),s&&(i.getVertexAttribute("uv",o,Hr),i.getVertexAttribute("uv",c,Wr),i.getVertexAttribute("uv",l,qr),h.uv=new fe().addScaledVector(Hr,d.x).addScaledVector(Wr,d.y).addScaledVector(qr,d.z)),r&&(i.getVertexAttribute("uv1",o,Hr),i.getVertexAttribute("uv1",c,Wr),i.getVertexAttribute("uv1",l,qr),h.uv1=new fe().addScaledVector(Hr,d.x).addScaledVector(Wr,d.y).addScaledVector(qr,d.z)),a&&(i.getVertexAttribute("normal",o,Fl),i.getVertexAttribute("normal",c,Ol),i.getVertexAttribute("normal",l,Bl),h.normal=new J().addScaledVector(Fl,d.x).addScaledVector(Ol,d.y).addScaledVector(Bl,d.z),h.normal.dot(n.direction)>0&&h.normal.multiplyScalar(-1));let u={a:o,b:c,c:l,normal:new J,materialIndex:0};Hs.getNormal(Gr,kr,Vr,u.normal),h.face=u,h.barycoord=d}return h}var yi=class extends on{constructor(t=null,e=1,n=1,s,r,a,o,c,l=Ne,h=Ne,d,u){super(null,a,o,c,l,h,s,r,d,u),this.isDataTexture=!0,this.image={data:t,width:e,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}};var Oi=new gs,ef=new fe(.5,.5),Jr=new J,bi=class{constructor(t=new Un,e=new Un,n=new Un,s=new Un,r=new Un,a=new Un){this.planes=[t,e,n,s,r,a]}set(t,e,n,s,r,a){let o=this.planes;return o[0].copy(t),o[1].copy(e),o[2].copy(n),o[3].copy(s),o[4].copy(r),o[5].copy(a),this}copy(t){let e=this.planes;for(let n=0;n<6;n++)e[n].copy(t.planes[n]);return this}setFromProjectionMatrix(t,e=Sn,n=!1){let s=this.planes,r=t.elements,a=r[0],o=r[1],c=r[2],l=r[3],h=r[4],d=r[5],u=r[6],m=r[7],g=r[8],x=r[9],p=r[10],f=r[11],M=r[12],A=r[13],y=r[14],C=r[15];if(s[0].setComponents(l-a,m-h,f-g,C-M).normalize(),s[1].setComponents(l+a,m+h,f+g,C+M).normalize(),s[2].setComponents(l+o,m+d,f+x,C+A).normalize(),s[3].setComponents(l-o,m-d,f-x,C-A).normalize(),n)s[4].setComponents(c,u,p,y).normalize(),s[5].setComponents(l-c,m-u,f-p,C-y).normalize();else if(s[4].setComponents(l-c,m-u,f-p,C-y).normalize(),e===Sn)s[5].setComponents(l+c,m+u,f+p,C+y).normalize();else if(e===fs)s[5].setComponents(c,u,p,y).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+e);return this}intersectsObject(t){if(t.boundingSphere!==void 0)t.boundingSphere===null&&t.computeBoundingSphere(),Oi.copy(t.boundingSphere).applyMatrix4(t.matrixWorld);else{let e=t.geometry;e.boundingSphere===null&&e.computeBoundingSphere(),Oi.copy(e.boundingSphere).applyMatrix4(t.matrixWorld)}return this.intersectsSphere(Oi)}intersectsSprite(t){Oi.center.set(0,0,0);let e=ef.distanceTo(t.center);return Oi.radius=.7071067811865476+e,Oi.applyMatrix4(t.matrixWorld),this.intersectsSphere(Oi)}intersectsSphere(t){let e=this.planes,n=t.center,s=-t.radius;for(let r=0;r<6;r++)if(e[r].distanceToPoint(n)<s)return!1;return!0}intersectsBox(t){let e=this.planes;for(let n=0;n<6;n++){let s=e[n];if(Jr.x=s.normal.x>0?t.max.x:t.min.x,Jr.y=s.normal.y>0?t.max.y:t.min.y,Jr.z=s.normal.z>0?t.max.z:t.min.z,s.distanceToPoint(Jr)<0)return!1}return!0}containsPoint(t){let e=this.planes;for(let n=0;n<6;n++)if(e[n].distanceToPoint(t)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},Gl=new Ce,ga=class i{constructor(){this.coordinateSystem=Sn,this._frustums=[],this._count=0}setFromArrayCamera(t){let e=t.cameras,n=this._frustums;for(let s=0;s<e.length;s++){let r=e[s];Gl.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[s]===void 0&&(n[s]=new bi),n[s].setFromProjectionMatrix(Gl,r.coordinateSystem,r.reversedDepth)}return this._count=e.length,this}getFrustum(t){return this._frustums[t]}intersectsObject(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsObject(t))return!0;return!1}intersectsSprite(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsSprite(t))return!0;return!1}intersectsSphere(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsSphere(t))return!0;return!1}intersectsBox(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].intersectsBox(t))return!0;return!1}containsPoint(t){let e=this._frustums;for(let n=0;n<this._count;n++)if(e[n].containsPoint(t))return!0;return!1}copy(t){this.coordinateSystem=t.coordinateSystem;let e=this._frustums,n=t._frustums;for(let s=0;s<t._count;s++)e[s]===void 0&&(e[s]=new bi),e[s].copy(n[s]);return this._count=t._count,this}clone(){return new i().copy(this)}};var Xs=class extends on{constructor(t=[],e=ci,n,s,r,a,o,c,l,h){super(t,e,n,s,r,a,o,c,l,h),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(t){this.image=t}};var ai=class extends on{constructor(t,e,n=Bn,s,r,a,o=Ne,c=Ne,l,h=Xn,d=1){if(h!==Xn&&h!==$n)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let u={width:t,height:e,depth:d};super(u,s,r,a,o,c,h,n,l),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(t){return super.copy(t),this.source=new ps(Object.assign({},t.image)),this.compareFunction=t.compareFunction,this}toJSON(t){let e=super.toJSON(t);return e.compareFunction=this.compareFunction,e}},Ys=class extends ai{constructor(t,e=Bn,n=ci,s,r,a=Ne,o=Ne,c,l=Xn){let h={width:t,height:t,depth:1},d=[h,h,h,h,h,h];super(t,t,e,n,s,r,a,o,c,l),this.image=d,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(t){this.image=t}},Zs=class extends on{constructor(t=null){super(),this.sourceTexture=t,this.isExternalTexture=!0}copy(t){return super.copy(t),this.sourceTexture=t.sourceTexture,this}},_s=class i extends wn{constructor(t=1,e=1,n=1,s=1,r=1,a=1){super(),this.type="BoxGeometry",this.parameters={width:t,height:e,depth:n,widthSegments:s,heightSegments:r,depthSegments:a};let o=this;s=Math.floor(s),r=Math.floor(r),a=Math.floor(a);let c=[],l=[],h=[],d=[],u=0,m=0;g("z","y","x",-1,-1,n,e,t,a,r,0),g("z","y","x",1,-1,n,e,-t,a,r,1),g("x","z","y",1,1,t,n,e,s,a,2),g("x","z","y",1,-1,t,n,-e,s,a,3),g("x","y","z",1,-1,t,e,n,s,r,4),g("x","y","z",-1,-1,t,e,-n,s,r,5),this.setIndex(c),this.setAttribute("position",new Ze(l,3)),this.setAttribute("normal",new Ze(h,3)),this.setAttribute("uv",new Ze(d,2));function g(x,p,f,M,A,y,C,T,_,E,V){let B=y/_,F=C/E,P=y/2,S=C/2,w=T/2,R=_+1,L=E+1,O=0,k=0,N=new J;for(let z=0;z<L;z++){let Y=z*F-S;for(let j=0;j<R;j++){let dt=j*B-P;N[x]=dt*M,N[p]=Y*A,N[f]=w,l.push(N.x,N.y,N.z),N[x]=0,N[p]=0,N[f]=T>0?1:-1,h.push(N.x,N.y,N.z),d.push(j/_),d.push(1-z/E),O+=1}}for(let z=0;z<E;z++)for(let Y=0;Y<_;Y++){let j=u+Y+R*z,dt=u+Y+R*(z+1),U=u+(Y+1)+R*(z+1),W=u+(Y+1)+R*z;c.push(j,dt,W),c.push(dt,U,W),k+=6}o.addGroup(m,k,V),m+=k,u+=O}}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.depth,t.widthSegments,t.heightSegments,t.depthSegments)}};var Js=class i extends wn{constructor(t=1,e=1,n=1,s=1){super(),this.type="PlaneGeometry",this.parameters={width:t,height:e,widthSegments:n,heightSegments:s};let r=t/2,a=e/2,o=Math.floor(n),c=Math.floor(s),l=o+1,h=c+1,d=t/o,u=e/c,m=[],g=[],x=[],p=[];for(let f=0;f<h;f++){let M=f*u-a;for(let A=0;A<l;A++){let y=A*d-r;g.push(y,-M,0),x.push(0,0,1),p.push(A/o),p.push(1-f/c)}}for(let f=0;f<c;f++)for(let M=0;M<o;M++){let A=M+l*f,y=M+l*(f+1),C=M+1+l*(f+1),T=M+1+l*f;m.push(A,y,T),m.push(y,C,T)}this.setIndex(m),this.setAttribute("position",new Ze(g,3)),this.setAttribute("normal",new Ze(x,3)),this.setAttribute("uv",new Ze(p,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.width,t.height,t.widthSegments,t.heightSegments)}};var rn=class i extends wn{constructor(t=1,e=32,n=16,s=0,r=Math.PI*2,a=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:t,widthSegments:e,heightSegments:n,phiStart:s,phiLength:r,thetaStart:a,thetaLength:o},e=Math.max(3,Math.floor(e)),n=Math.max(2,Math.floor(n));let c=Math.min(a+o,Math.PI),l=0,h=[],d=new J,u=new J,m=[],g=[],x=[],p=[];for(let f=0;f<=n;f++){let M=[],A=f/n,y=a+A*o,C=t*Math.cos(y),T=Math.sqrt(t*t-C*C),_=0;f===0&&a===0?_=.5/e:f===n&&c===Math.PI&&(_=-.5/e);for(let E=0;E<=e;E++){let V=E/e,B=s+V*r;d.x=-T*Math.cos(B),d.y=C,d.z=T*Math.sin(B),g.push(d.x,d.y,d.z),u.copy(d).normalize(),x.push(u.x,u.y,u.z),p.push(V+_,1-A),M.push(l++)}h.push(M)}for(let f=0;f<n;f++)for(let M=0;M<e;M++){let A=h[f][M+1],y=h[f][M],C=h[f+1][M],T=h[f+1][M+1];(f!==0||a>0)&&m.push(A,y,T),(f!==n-1||c<Math.PI)&&m.push(y,C,T)}this.setIndex(m),this.setAttribute("position",new Ze(g,3)),this.setAttribute("normal",new Ze(x,3)),this.setAttribute("uv",new Ze(p,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.widthSegments,t.heightSegments,t.phiStart,t.phiLength,t.thetaStart,t.thetaLength)}};var xs=class i extends wn{constructor(t=1,e=.4,n=12,s=48,r=Math.PI*2,a=0,o=Math.PI*2){super(),this.type="TorusGeometry",this.parameters={radius:t,tube:e,radialSegments:n,tubularSegments:s,arc:r,thetaStart:a,thetaLength:o},n=Math.floor(n),s=Math.floor(s);let c=[],l=[],h=[],d=[],u=new J,m=new J,g=new J;for(let x=0;x<=n;x++){let p=a+x/n*o;for(let f=0;f<=s;f++){let M=f/s*r;m.x=(t+e*Math.cos(p))*Math.cos(M),m.y=(t+e*Math.cos(p))*Math.sin(M),m.z=e*Math.sin(p),l.push(m.x,m.y,m.z),u.x=t*Math.cos(M),u.y=t*Math.sin(M),g.subVectors(m,u).normalize(),h.push(g.x,g.y,g.z),d.push(f/s),d.push(x/n)}}for(let x=1;x<=n;x++)for(let p=1;p<=s;p++){let f=(s+1)*x+p-1,M=(s+1)*(x-1)+p-1,A=(s+1)*(x-1)+p,y=(s+1)*x+p;c.push(f,M,y),c.push(M,A,y)}this.setIndex(c),this.setAttribute("position",new Ze(l,3)),this.setAttribute("normal",new Ze(h,3)),this.setAttribute("uv",new Ze(d,2))}copy(t){return super.copy(t),this.parameters=Object.assign({},t.parameters),this}static fromJSON(t){return new i(t.radius,t.tube,t.radialSegments,t.tubularSegments,t.arc,t.thetaStart,t.thetaLength)}};function Wi(i){let t={};for(let e in i){t[e]={};for(let n in i[e]){let s=i[e][n];if(kl(s))s.isRenderTargetTexture?(ee("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),t[e][n]=null):t[e][n]=s.clone();else if(Array.isArray(s))if(kl(s[0])){let r=[];for(let a=0,o=s.length;a<o;a++)r[a]=s[a].clone();t[e][n]=r}else t[e][n]=s.slice();else t[e][n]=s}}return t}function tn(i){let t={};for(let e=0;e<i.length;e++){let n=Wi(i[e]);for(let s in n)t[s]=n[s]}return t}function kl(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function nf(i){let t=[];for(let e=0;e<i.length;e++)t.push(i[e].clone());return t}function kc(i){let t=i.getRenderTarget();return t===null?i.outputColorSpace:t.isXRRenderTarget===!0?t.texture.colorSpace:ve.workingColorSpace}var Lh={clone:Wi,merge:tn},sf=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,rf=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Zn=class extends Mi{constructor(t){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=sf,this.fragmentShader=rf,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,t!==void 0&&this.setValues(t)}copy(t){return super.copy(t),this.fragmentShader=t.fragmentShader,this.vertexShader=t.vertexShader,this.uniforms=Wi(t.uniforms),this.uniformsGroups=nf(t.uniformsGroups),this.defines=Object.assign({},t.defines),this.linewidth=t.linewidth,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.fog=t.fog,this.lights=t.lights,this.clipping=t.clipping,this.extensions=Object.assign({},t.extensions),this.glslVersion=t.glslVersion,this.defaultAttributeValues=Object.assign({},t.defaultAttributeValues),this.index0AttributeName=t.index0AttributeName,this.uniformsNeedUpdate=t.uniformsNeedUpdate,this}toJSON(t){let e=super.toJSON(t);e.glslVersion=this.glslVersion,e.uniforms={};for(let s in this.uniforms){let a=this.uniforms[s].value;a&&a.isTexture?e.uniforms[s]={type:"t",value:a.toJSON(t).uuid}:a&&a.isColor?e.uniforms[s]={type:"c",value:a.getHex()}:a&&a.isVector2?e.uniforms[s]={type:"v2",value:a.toArray()}:a&&a.isVector3?e.uniforms[s]={type:"v3",value:a.toArray()}:a&&a.isVector4?e.uniforms[s]={type:"v4",value:a.toArray()}:a&&a.isMatrix3?e.uniforms[s]={type:"m3",value:a.toArray()}:a&&a.isMatrix4?e.uniforms[s]={type:"m4",value:a.toArray()}:e.uniforms[s]={value:a}}Object.keys(this.defines).length>0&&(e.defines=this.defines),e.vertexShader=this.vertexShader,e.fragmentShader=this.fragmentShader,e.lights=this.lights,e.clipping=this.clipping;let n={};for(let s in this.extensions)this.extensions[s]===!0&&(n[s]=!0);return Object.keys(n).length>0&&(e.extensions=n),e}fromJSON(t,e){if(super.fromJSON(t,e),t.uniforms!==void 0)for(let n in t.uniforms){let s=t.uniforms[n];switch(this.uniforms[n]={},s.type){case"t":this.uniforms[n].value=e[s.value]||null;break;case"c":this.uniforms[n].value=new se().setHex(s.value);break;case"v2":this.uniforms[n].value=new fe().fromArray(s.value);break;case"v3":this.uniforms[n].value=new J().fromArray(s.value);break;case"v4":this.uniforms[n].value=new Re().fromArray(s.value);break;case"m3":this.uniforms[n].value=new ie().fromArray(s.value);break;case"m4":this.uniforms[n].value=new Ce().fromArray(s.value);break;default:this.uniforms[n].value=s.value}}if(t.defines!==void 0&&(this.defines=t.defines),t.vertexShader!==void 0&&(this.vertexShader=t.vertexShader),t.fragmentShader!==void 0&&(this.fragmentShader=t.fragmentShader),t.glslVersion!==void 0&&(this.glslVersion=t.glslVersion),t.extensions!==void 0)for(let n in t.extensions)this.extensions[n]=t.extensions[n];return t.lights!==void 0&&(this.lights=t.lights),t.clipping!==void 0&&(this.clipping=t.clipping),this}},_a=class extends Zn{constructor(t){super(t),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},xa=class extends Mi{constructor(t){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new se(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new se(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=_o,this.normalScale=new fe(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new cn,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(t)}copy(t){return super.copy(t),this.defines={STANDARD:""},this.color.copy(t.color),this.roughness=t.roughness,this.metalness=t.metalness,this.map=t.map,this.lightMap=t.lightMap,this.lightMapIntensity=t.lightMapIntensity,this.aoMap=t.aoMap,this.aoMapIntensity=t.aoMapIntensity,this.emissive.copy(t.emissive),this.emissiveMap=t.emissiveMap,this.emissiveIntensity=t.emissiveIntensity,this.bumpMap=t.bumpMap,this.bumpScale=t.bumpScale,this.normalMap=t.normalMap,this.normalMapType=t.normalMapType,this.normalScale.copy(t.normalScale),this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.roughnessMap=t.roughnessMap,this.metalnessMap=t.metalnessMap,this.alphaMap=t.alphaMap,this.envMap=t.envMap,this.envMapRotation.copy(t.envMapRotation),this.envMapIntensity=t.envMapIntensity,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this.wireframeLinecap=t.wireframeLinecap,this.wireframeLinejoin=t.wireframeLinejoin,this.flatShading=t.flatShading,this.fog=t.fog,this}},oi=class extends xa{constructor(t){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new fe(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new se(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new se(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new se(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(t)}get anisotropy(){return this._anisotropy}set anisotropy(t){this._anisotropy>0!=t>0&&this.version++,this._anisotropy=t}get clearcoat(){return this._clearcoat}set clearcoat(t){this._clearcoat>0!=t>0&&this.version++,this._clearcoat=t}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(t){this._diffuseRoughness>0!=t>0&&this.version++,this._diffuseRoughness=t}get iridescence(){return this._iridescence}set iridescence(t){this._iridescence>0!=t>0&&this.version++,this._iridescence=t}get dispersion(){return this._dispersion}set dispersion(t){this._dispersion>0!=t>0&&this.version++,this._dispersion=t}get reflectivity(){return _e(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(t){this.ior=(1+.4*t)/(1-.4*t)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(t){this._retroreflectivity>0!=t>0&&this.version++,this._retroreflectivity=t}get sheen(){return this._sheen}set sheen(t){this._sheen>0!=t>0&&this.version++,this._sheen=t}get transmission(){return this._transmission}set transmission(t){this._transmission>0!=t>0&&this.version++,this._transmission=t}get iridescenceThicknessRange(){return Tn('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(t){Tn('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=t[0],this.iridescenceThicknessMaximum=t[1]}copy(t){return super.copy(t),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=t.anisotropy,this.anisotropyRotation=t.anisotropyRotation,this.anisotropyMap=t.anisotropyMap,this.clearcoat=t.clearcoat,this.clearcoatMap=t.clearcoatMap,this.clearcoatRoughness=t.clearcoatRoughness,this.clearcoatRoughnessMap=t.clearcoatRoughnessMap,this.clearcoatNormalMap=t.clearcoatNormalMap,this.clearcoatNormalScale.copy(t.clearcoatNormalScale),this.diffuseRoughness=t.diffuseRoughness,this.diffuseRoughnessMap=t.diffuseRoughnessMap,this.dispersion=t.dispersion,this.ior=t.ior,this.iridescence=t.iridescence,this.iridescenceMap=t.iridescenceMap,this.iridescenceIOR=t.iridescenceIOR,this.iridescenceThicknessMinimum=t.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=t.iridescenceThicknessMaximum,this.iridescenceThicknessMap=t.iridescenceThicknessMap,this.retroreflectivity=t.retroreflectivity,this.sheen=t.sheen,this.sheenColor.copy(t.sheenColor),this.sheenColorMap=t.sheenColorMap,this.sheenRoughness=t.sheenRoughness,this.sheenRoughnessMap=t.sheenRoughnessMap,this.transmission=t.transmission,this.transmissionMap=t.transmissionMap,this.thickness=t.thickness,this.thicknessMap=t.thicknessMap,this.attenuationDistance=t.attenuationDistance,this.attenuationColor.copy(t.attenuationColor),this.specularIntensity=t.specularIntensity,this.specularIntensityMap=t.specularIntensityMap,this.specularColor.copy(t.specularColor),this.specularColorMap=t.specularColorMap,this}};var va=class extends Mi{constructor(t){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=xh,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(t)}copy(t){return super.copy(t),this.depthPacking=t.depthPacking,this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this.wireframe=t.wireframe,this.wireframeLinewidth=t.wireframeLinewidth,this}},Ma=class extends Mi{constructor(t){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(t)}copy(t){return super.copy(t),this.map=t.map,this.alphaMap=t.alphaMap,this.displacementMap=t.displacementMap,this.displacementScale=t.displacementScale,this.displacementBias=t.displacementBias,this}};function os(i,t){return!i||i.constructor===t?i:typeof t.BYTES_PER_ELEMENT=="number"?new t(i):Array.prototype.slice.call(i)}function $r(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}var Si=class{constructor(t,e,n,s){this.parameterPositions=t,this._cachedIndex=0,this.resultBuffer=s!==void 0?s:new e.constructor(n),this.sampleValues=e,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(t){let e=this.parameterPositions,n=this._cachedIndex,s=e[n],r=e[n-1];n:{t:{let a;e:{i:if(!(t<s)){for(let o=n+2;;){if(s===void 0){if(t<r)break i;return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=s,s=e[++n],t<s)break t}a=e.length;break e}if(!(t>=r)){let o=e[1];t<o&&(n=2,r=o);for(let c=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===c)break;if(s=r,r=e[--n-1],t>=r)break t}a=n,n=0;break e}break n}for(;n<a;){let o=n+a>>>1;t<e[o]?a=o:n=o+1}if(s=e[n],r=e[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(s===void 0)return n=e.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,s)}return this.interpolate_(n,r,t,s)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(t){let e=this.resultBuffer,n=this.sampleValues,s=this.valueSize,r=t*s;for(let a=0;a!==s;++a)e[a]=n[r+a];return e}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},ya=class extends Si{constructor(t,e,n,s){super(t,e,n,s),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:oc,endingEnd:oc}}intervalChanged_(t,e,n){let s=this.parameterPositions,r=t-2,a=t+1,o=s[r],c=s[a];if(o===void 0)switch(this.getSettings_().endingStart){case cc:r=t,o=2*e-n;break;case lc:r=s.length-2,o=e+s[r]-s[r+1];break;default:r=t,o=n}if(c===void 0)switch(this.getSettings_().endingEnd){case cc:a=t,c=2*n-e;break;case lc:a=1,c=n+s[1]-s[0];break;default:a=t-1,c=e}let l=(n-e)*.5,h=this.valueSize;this._weightPrev=l/(e-o),this._weightNext=l/(c-n),this._offsetPrev=r*h,this._offsetNext=a*h}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,h=this._offsetPrev,d=this._offsetNext,u=this._weightPrev,m=this._weightNext,g=(n-e)/(s-e),x=g*g,p=x*g,f=-u*p+2*u*x-u*g,M=(1+u)*p+(-1.5-2*u)*x+(-.5+u)*g+1,A=(-1-m)*p+(1.5+m)*x+.5*g,y=m*p-m*x;for(let C=0;C!==o;++C)r[C]=f*a[h+C]+M*a[l+C]+A*a[c+C]+y*a[d+C];return r}},ba=class extends Si{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,h=(n-e)/(s-e),d=1-h;for(let u=0;u!==o;++u)r[u]=a[l+u]*d+a[c+u]*h;return r}},Sa=class extends Si{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t){return this.copySampleValue_(t-1)}},Ta=class extends Si{interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=t*o,l=c-o,h=this.inTangents,d=this.outTangents;if(!h||!d){let g=(n-e)/(s-e),x=1-g;for(let p=0;p!==o;++p)r[p]=a[l+p]*x+a[c+p]*g;return r}let u=o*2,m=t-1;for(let g=0;g!==o;++g){let x=a[l+g],p=a[c+g],f=m*u+g*2,M=d[f],A=d[f+1],y=t*u+g*2,C=h[y],T=h[y+1],_=of(n,e,M,C,s);r[g]=Dh(_,x,A,T,p)}return r}};function Dh(i,t,e,n,s){let r=1-i;return r*r*r*t+3*r*r*i*e+3*r*i*i*n+i*i*i*s}function af(i,t,e,n,s){let r=1-i;return 3*r*r*(e-t)+6*r*i*(n-e)+3*i*i*(s-n)}function of(i,t,e,n,s){let r=(i-t)/(s-t);for(let a=0;a<8;a++){let o=Dh(r,t,e,n,s)-i;if(Math.abs(o)<1e-10)break;let c=af(r,t,e,n,s);if(Math.abs(c)<1e-10)break;r=Math.max(0,Math.min(1,r-o/c))}return r}var xn=class{constructor(t,e,n,s){if(t===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(e===void 0||e.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+t);this.name=t,this.times=os(e,this.TimeBufferType),this.values=os(n,this.ValueBufferType),this.setInterpolation(s||this.DefaultInterpolation)}static toJSON(t){let e=t.constructor,n;if(e.toJSON!==this.toJSON)n=e.toJSON(t);else{n={name:t.name,times:os(t.times,Array),values:os(t.values,Array)};let s=t.getInterpolation();s!==t.DefaultInterpolation&&(n.interpolation=s),$r(t.settings)&&(n.settings={inTangents:os(t.settings.inTangents,Array),outTangents:os(t.settings.outTangents,Array)})}return n.type=t.ValueTypeName,n}InterpolantFactoryMethodDiscrete(t){return new Sa(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodLinear(t){return new ba(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodSmooth(t){return new ya(this.times,this.values,this.getValueSize(),t)}InterpolantFactoryMethodBezier(t){let e=new Ta(this.times,this.values,this.getValueSize(),t);return this.settings&&(e.inTangents=this.settings.inTangents,e.outTangents=this.settings.outTangents),e}setInterpolation(t){let e;switch(t){case Os:e=this.InterpolantFactoryMethodDiscrete;break;case ha:e=this.InterpolantFactoryMethodLinear;break;case ta:e=this.InterpolantFactoryMethodSmooth;break;case ac:e=this.InterpolantFactoryMethodBezier;break}if(e===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(t!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return ee("KeyframeTrack:",n),this}return this.createInterpolant=e,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Os;case this.InterpolantFactoryMethodLinear:return ha;case this.InterpolantFactoryMethodSmooth:return ta;case this.InterpolantFactoryMethodBezier:return ac}}getValueSize(){return this.values.length/this.times.length}shift(t){if(t!==0){let e=this.times;for(let n=0,s=e.length;n!==s;++n)e[n]+=t;$r(this.settings)&&(Vl(this.settings.inTangents,t),Vl(this.settings.outTangents,t))}return this}scale(t){if(t!==1){let e=this.times;for(let n=0,s=e.length;n!==s;++n)e[n]*=t;$r(this.settings)&&(Hl(this.settings.inTangents,t),Hl(this.settings.outTangents,t))}return this}trim(t,e){let n=this.times,s=n.length,r=0,a=s-1;for(;r!==s&&n[r]<t;)++r;for(;a!==-1&&n[a]>e;)--a;if(++a,r!==0||a!==s){r>=a&&(a=Math.max(a,1),r=a-1);let o=this.getValueSize();this.times=n.slice(r,a),this.values=this.values.slice(r*o,a*o)}return this}validate(){let t=!0,e=this.getValueSize();e-Math.floor(e)!==0&&(Qt("KeyframeTrack: Invalid value size in track.",this),t=!1);let n=this.times,s=this.values,r=n.length;r===0&&(Qt("KeyframeTrack: Track is empty.",this),t=!1);let a=null;for(let o=0;o!==r;o++){let c=n[o];if(typeof c=="number"&&isNaN(c)){Qt("KeyframeTrack: Time is not a valid number.",this,o,c),t=!1;break}if(a!==null&&a>c){Qt("KeyframeTrack: Out of order keys.",this,o,c,a),t=!1;break}a=c}if(s!==void 0&&Du(s))for(let o=0,c=s.length;o!==c;++o){let l=s[o];if(isNaN(l)){Qt("KeyframeTrack: Value is not a valid number.",this,o,l),t=!1;break}}return t}optimize(){let t=this.times.slice(),e=this.values.slice(),n=this.getValueSize(),s=this.getInterpolation()===ta,r=t.length-1,a=1;for(let o=1;o<r;++o){let c=!1,l=t[o],h=t[o+1];if(l!==h&&(o!==1||l!==t[0]))if(s)c=!0;else{let d=o*n,u=d-n,m=d+n;for(let g=0;g!==n;++g){let x=e[d+g];if(x!==e[u+g]||x!==e[m+g]){c=!0;break}}}if(c){if(o!==a){t[a]=t[o];let d=o*n,u=a*n;for(let m=0;m!==n;++m)e[u+m]=e[d+m]}++a}}if(r>0){t[a]=t[r];for(let o=r*n,c=a*n,l=0;l!==n;++l)e[c+l]=e[o+l];++a}return a!==t.length?(this.times=t.slice(0,a),this.values=e.slice(0,a*n)):(this.times=t,this.values=e),this}clone(){let t=this.times.slice(),e=this.values.slice(),n=this.constructor,s=new n(this.name,t,e);return s.createInterpolant=this.createInterpolant,$r(this.settings)&&(s.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),s}};function Vl(i,t){for(let e=0,n=i.length;e!==n;e+=2)i[e]+=t}function Hl(i,t){for(let e=0,n=i.length;e!==n;e+=2)i[e]*=t}xn.prototype.ValueTypeName="";xn.prototype.TimeBufferType=Float32Array;xn.prototype.ValueBufferType=Float32Array;xn.prototype.DefaultInterpolation=ha;var Ti=class extends xn{constructor(t,e,n){super(t,e,n)}};Ti.prototype.ValueTypeName="bool";Ti.prototype.ValueBufferType=Array;Ti.prototype.DefaultInterpolation=Os;Ti.prototype.InterpolantFactoryMethodLinear=void 0;Ti.prototype.InterpolantFactoryMethodSmooth=void 0;var wa=class extends xn{constructor(t,e,n,s){super(t,e,n,s)}};wa.prototype.ValueTypeName="color";var Aa=class extends xn{constructor(t,e,n,s){super(t,e,n,s)}};Aa.prototype.ValueTypeName="number";var Ea=class extends Si{constructor(t,e,n,s){super(t,e,n,s)}interpolate_(t,e,n,s){let r=this.resultBuffer,a=this.sampleValues,o=this.valueSize,c=(n-e)/(s-e),l=t*o;for(let h=l+o;l!==h;l+=4)Be.slerpFlat(r,0,a,l-o,a,l,c);return r}},$s=class extends xn{constructor(t,e,n,s){super(t,e,n,s)}InterpolantFactoryMethodLinear(t){return new Ea(this.times,this.values,this.getValueSize(),t)}};$s.prototype.ValueTypeName="quaternion";$s.prototype.InterpolantFactoryMethodSmooth=void 0;var wi=class extends xn{constructor(t,e,n){super(t,e,n)}};wi.prototype.ValueTypeName="string";wi.prototype.ValueBufferType=Array;wi.prototype.DefaultInterpolation=Os;wi.prototype.InterpolantFactoryMethodLinear=void 0;wi.prototype.InterpolantFactoryMethodSmooth=void 0;var Ca=class extends xn{constructor(t,e,n,s){super(t,e,n,s)}};Ca.prototype.ValueTypeName="vector";var Ra=class{constructor(t,e,n){let s=this,r=!1,a=0,o=0,c,l=[];this.onStart=void 0,this.onLoad=t,this.onProgress=e,this.onError=n,this._abortController=null,this.itemStart=function(h){o++,r===!1&&s.onStart!==void 0&&s.onStart(h,a,o),r=!0},this.itemEnd=function(h){a++,s.onProgress!==void 0&&s.onProgress(h,a,o),a===o&&(r=!1,s.onLoad!==void 0&&s.onLoad())},this.itemError=function(h){s.onError!==void 0&&s.onError(h)},this.resolveURL=function(h){return h=h.normalize("NFC"),c?c(h):h},this.setURLModifier=function(h){return c=h,this},this.addHandler=function(h,d){return l.push(h,d),this},this.removeHandler=function(h){let d=l.indexOf(h);return d!==-1&&l.splice(d,2),this},this.getHandler=function(h){for(let d=0,u=l.length;d<u;d+=2){let m=l[d],g=l[d+1];if(m.global&&(m.lastIndex=0),m.test(h))return g}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},Nh=new Ra,Ia=class{constructor(t){this.manager=t!==void 0?t:Nh,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(t,e){let n=this;return new Promise(function(s,r){n.load(t,s,e,r)})}parse(){}setCrossOrigin(t){return this.crossOrigin=t,this}setWithCredentials(t){return this.withCredentials=t,this}setPath(t){return this.path=t,this}setResourcePath(t){return this.resourcePath=t,this}setRequestHeader(t){return this.requestHeader=t,this}setPriority(t){return this.priority=t,this}setCache(t){return this.cache=t,this}abort(){return this}};Ia.DEFAULT_MATERIAL_NAME="__DEFAULT";var Ks=class extends ln{static registerNode(t){this.prototype._lightNode=t}constructor(t,e=1){super(),this.isLight=!0,this.type="Light",this.color=new se(t),this.intensity=e}copy(t,e){return super.copy(t,e),this.color.copy(t.color),this.intensity=t.intensity,this}toJSON(t){let e=super.toJSON(t);return e.object.color=this.color.getHex(),e.object.intensity=this.intensity,e}},Qs=class extends Ks{constructor(t,e,n){super(t,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(ln.DEFAULT_UP),this.updateMatrix(),this.groundColor=new se(e)}copy(t,e){return super.copy(t,e),this.groundColor.copy(t.groundColor),this}toJSON(t){let e=super.toJSON(t);return e.object.groundColor=this.groundColor.getHex(),e}},rc=new Ce,Wl=new J,ql=new J,Pa=class{constructor(t){this.camera=t,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new fe(512,512),this.mapType=un,this.map=null,this.mapPass=null,this.matrix=new Ce,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new bi,this._frameExtents=new fe(1,1),this._viewportCount=1,this._viewports=[new Re(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(t){let e=this.camera;Wl.setFromMatrixPosition(t.matrixWorld),e.position.copy(Wl),ql.setFromMatrixPosition(t.target.matrixWorld),e.lookAt(ql),e.updateMatrixWorld(),this._updateMatrix(e,this.matrix,this._frustum)}_updateMatrix(t,e,n,s){rc.multiplyMatrices(t.projectionMatrix,t.matrixWorldInverse),n.setFromProjectionMatrix(rc,t.coordinateSystem,t.reversedDepth);let r=this._frameExtents,a=s?s.z/r.x:1,o=s?s.w/r.y:1,c=s?s.x/r.x:0,l=s?s.y/r.y:0;t.coordinateSystem===fs||t.reversedDepth?e.set(.5*a,0,0,.5*a+c,0,.5*o,0,.5*o+l,0,0,1,0,0,0,0,1):e.set(.5*a,0,0,.5*a+c,0,.5*o,0,.5*o+l,0,0,.5,.5,0,0,0,1),e.multiply(rc)}getViewport(t){return this._viewports[t]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(t){return this.camera=t.camera.clone(),this.intensity=t.intensity,this.bias=t.bias,this.radius=t.radius,this.autoUpdate=t.autoUpdate,this.needsUpdate=t.needsUpdate,this.normalBias=t.normalBias,this.blurSamples=t.blurSamples,this.mapSize.copy(t.mapSize),this.mapType=t.mapType,this.biasNode=t.biasNode,this.filterNode=t.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let t={};return t.intensity=this.intensity,t.bias=this.bias,t.normalBias=this.normalBias,t.radius=this.radius,t.autoUpdate=this.autoUpdate,t.blurSamples=this.blurSamples,t.mapSize=this.mapSize.toArray(),t.mapType=this.mapType,t.camera=this.camera.toJSON(!1).object,delete t.camera.matrix,t}},Kr=new J,Qr=new Be,qn=new J,js=class extends ln{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Ce,this.projectionMatrix=new Ce,this.projectionMatrixInverse=new Ce,this.coordinateSystem=Sn,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(t,e){return super.copy(t,e),this.matrixWorldInverse.copy(t.matrixWorldInverse),this.projectionMatrix.copy(t.projectionMatrix),this.projectionMatrixInverse.copy(t.projectionMatrixInverse),this.coordinateSystem=t.coordinateSystem,this}getWorldDirection(t){return super.getWorldDirection(t).negate()}updateMatrixWorld(t){super.updateMatrixWorld(t),this.matrixWorld.decompose(Kr,Qr,qn),qn.x===1&&qn.y===1&&qn.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Kr,Qr,qn.set(1,1,1)).invert()}updateWorldMatrix(t,e,n=!1){let s=super.updateWorldMatrix(t,e,n);return this.matrixWorld.decompose(Kr,Qr,qn),qn.x===1&&qn.y===1&&qn.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(Kr,Qr,qn.set(1,1,1)).invert(),s}clone(){return new this.constructor().copy(this)}},_i=new J,Xl=new fe,Yl=new fe,sn=class extends js{constructor(t=50,e=1,n=.1,s=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=t,this.zoom=1,this.near=n,this.far=s,this.focus=10,this.aspect=e,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.fov=t.fov,this.zoom=t.zoom,this.near=t.near,this.far=t.far,this.focus=t.focus,this.aspect=t.aspect,this.view=t.view===null?null:Object.assign({},t.view),this.filmGauge=t.filmGauge,this.filmOffset=t.filmOffset,this}setFocalLength(t){let e=.5*this.getFilmHeight()/t;this.fov=ua*2*Math.atan(e),this.updateProjectionMatrix()}getFocalLength(){let t=Math.tan(Fo*.5*this.fov);return .5*this.getFilmHeight()/t}getEffectiveFOV(){return ua*2*Math.atan(Math.tan(Fo*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(t,e,n){_i.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),e.set(_i.x,_i.y).multiplyScalar(-t/_i.z),_i.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(_i.x,_i.y).multiplyScalar(-t/_i.z)}getViewSize(t,e){return this.getViewBounds(t,Xl,Yl),e.subVectors(Yl,Xl)}setViewOffset(t,e,n,s,r,a){this.aspect=t/e,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=this.near,e=t*Math.tan(Fo*.5*this.fov)/this.zoom,n=2*e,s=this.aspect*n,r=-.5*s,a=this.view;if(this.view!==null&&this.view.enabled){let c=a.fullWidth,l=a.fullHeight;r+=a.offsetX*s/c,e-=a.offsetY*n/l,s*=a.width/c,n*=a.height/l}let o=this.filmOffset;o!==0&&(r+=t*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+s,e,e-n,t,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.fov=this.fov,e.object.zoom=this.zoom,e.object.near=this.near,e.object.far=this.far,e.object.focus=this.focus,e.object.aspect=this.aspect,this.view!==null&&(e.object.view=Object.assign({},this.view)),e.object.filmGauge=this.filmGauge,e.object.filmOffset=this.filmOffset,e}};var tr=class extends js{constructor(t=-1,e=1,n=1,s=-1,r=.1,a=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=t,this.right=e,this.top=n,this.bottom=s,this.near=r,this.far=a,this.updateProjectionMatrix()}copy(t,e){return super.copy(t,e),this.left=t.left,this.right=t.right,this.top=t.top,this.bottom=t.bottom,this.near=t.near,this.far=t.far,this.zoom=t.zoom,this.view=t.view===null?null:Object.assign({},t.view),this}setViewOffset(t,e,n,s,r,a){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=t,this.view.fullHeight=e,this.view.offsetX=n,this.view.offsetY=s,this.view.width=r,this.view.height=a,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let t=(this.right-this.left)/(2*this.zoom),e=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,s=(this.top+this.bottom)/2,r=n-t,a=n+t,o=s+e,c=s-e;if(this.view!==null&&this.view.enabled){let l=(this.right-this.left)/this.view.fullWidth/this.zoom,h=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=l*this.view.offsetX,a=r+l*this.view.width,o-=h*this.view.offsetY,c=o-h*this.view.height}this.projectionMatrix.makeOrthographic(r,a,o,c,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(t){let e=super.toJSON(t);return e.object.zoom=this.zoom,e.object.left=this.left,e.object.right=this.right,e.object.top=this.top,e.object.bottom=this.bottom,e.object.near=this.near,e.object.far=this.far,this.view!==null&&(e.object.view=Object.assign({},this.view)),e}},hc=class extends Pa{constructor(){super(new tr(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},zi=class extends Ks{constructor(t,e){super(t,e),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(ln.DEFAULT_UP),this.updateMatrix(),this.target=new ln,this.shadow=new hc}dispose(){super.dispose(),this.shadow.dispose()}copy(t,e){return super.copy(t,e),this.target=t.target.clone(),this.shadow=t.shadow.clone(),this}toJSON(t){let e=super.toJSON(t);return e.object.shadow=this.shadow.toJSON(),e.object.target=this.target.uuid,e}};var cs=-90,ls=1,vs=class extends ln{constructor(t,e,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let s=new sn(cs,ls,t,e);s.layers=this.layers,this.add(s);let r=new sn(cs,ls,t,e);r.layers=this.layers,this.add(r);let a=new sn(cs,ls,t,e);a.layers=this.layers,this.add(a);let o=new sn(cs,ls,t,e);o.layers=this.layers,this.add(o);let c=new sn(cs,ls,t,e);c.layers=this.layers,this.add(c);let l=new sn(cs,ls,t,e);l.layers=this.layers,this.add(l)}updateCoordinateSystem(){let t=this.coordinateSystem,e=this.children.concat(),[n,s,r,a,o,c]=e;for(let l of e)this.remove(l);if(t===Sn)n.up.set(0,1,0),n.lookAt(1,0,0),s.up.set(0,1,0),s.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),a.up.set(0,0,1),a.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(t===fs)n.up.set(0,-1,0),n.lookAt(-1,0,0),s.up.set(0,-1,0),s.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),a.up.set(0,0,-1),a.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+t);for(let l of e)this.add(l),l.updateMatrixWorld()}update(t,e){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:s}=this;this.coordinateSystem!==t.coordinateSystem&&(this.coordinateSystem=t.coordinateSystem,this.updateCoordinateSystem());let[r,a,o,c,l,h]=this.children,d=t.getRenderTarget(),u=t.getActiveCubeFace(),m=t.getActiveMipmapLevel(),g=t.xr.enabled;t.xr.enabled=!1;let x=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let p=!1;t.isWebGLRenderer===!0?p=t.state.buffers.depth.getReversed():p=t.reversedDepthBuffer,t.setRenderTarget(n,0,s),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,r),t.setRenderTarget(n,1,s),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,a),t.setRenderTarget(n,2,s),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,o),t.setRenderTarget(n,3,s),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,c),t.setRenderTarget(n,4,s),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,l),n.texture.mipmapsAutoUpdate=x,t.setRenderTarget(n,5,s),p&&t.autoClear===!1&&t.clearDepth(),t.render(e,h),t.setRenderTarget(d,u,m),t.xr.enabled=g,n.texture.needsPMREMUpdate=!0}},La=class extends sn{constructor(t=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=t,this.perCameraFrustumCulled=!1}};var Vc="\\[\\]\\.:\\/",cf=new RegExp("["+Vc+"]","g"),Hc="[^"+Vc+"]",lf="[^"+Vc.replace("\\.","")+"]",hf=/((?:WC+[\/:])*)/.source.replace("WC",Hc),uf=/(WCOD+)?/.source.replace("WCOD",lf),ff=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",Hc),df=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",Hc),pf=new RegExp("^"+hf+uf+ff+df+"$"),mf=["material","materials","bones","map"],jr=["__proto__","constructor","prototype"],uc=class{constructor(t,e,n){let s=n||De.parseTrackName(e);this._targetGroup=t,this._bindings=t.subscribe_(e,s)}getValue(t,e){this.bind();let n=this._targetGroup.nCachedObjects_,s=this._bindings[n];s!==void 0&&s.getValue(t,e)}setValue(t,e){let n=this._bindings;for(let s=this._targetGroup.nCachedObjects_,r=n.length;s!==r;++s)n[s].setValue(t,e)}bind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].bind()}unbind(){let t=this._bindings;for(let e=this._targetGroup.nCachedObjects_,n=t.length;e!==n;++e)t[e].unbind()}},De=class i{constructor(t,e,n){this.path=e,this.parsedPath=n||i.parseTrackName(e),this.node=i.findNode(t,this.parsedPath.nodeName),this.rootNode=t,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(t,e,n){return t&&t.isAnimationObjectGroup?new i.Composite(t,e,n):new i(t,e,n)}static sanitizeNodeName(t){return t.replace(/\s/g,"_").replace(cf,"")}static parseTrackName(t){let e=pf.exec(t);if(e===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+t);let n={nodeName:e[2],objectName:e[3],objectIndex:e[4],propertyName:e[5],propertyIndex:e[6]},s=n.nodeName&&n.nodeName.lastIndexOf(".");if(s!==void 0&&s!==-1){let r=n.nodeName.substring(s+1);mf.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,s),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+t);return n}static findNode(t,e){if(e===void 0||e===""||e==="."||e===-1||e===t.name||e===t.uuid)return t;if(t.skeleton){let n=t.skeleton.getBoneByName(e);if(n!==void 0)return n}if(t.children){let n=function(r){for(let a=0;a<r.length;a++){let o=r[a];if(o.name===e||o.uuid===e)return o;let c=n(o.children);if(c)return c}return null},s=n(t.children);if(s)return s}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(t,e){t[e]=this.targetObject[this.propertyName]}_getValue_array(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)t[e++]=n[s]}_getValue_arrayElement(t,e){t[e]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(t,e){this.resolvedProperty.toArray(t,e)}_setValue_direct(t,e){this.targetObject[this.propertyName]=t[e]}_setValue_direct_setNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(t,e){this.targetObject[this.propertyName]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++]}_setValue_array_setNeedsUpdate(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(t,e){let n=this.resolvedProperty;for(let s=0,r=n.length;s!==r;++s)n[s]=t[e++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(t,e){this.resolvedProperty[this.propertyIndex]=t[e]}_setValue_arrayElement_setNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty[this.propertyIndex]=t[e],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(t,e){this.resolvedProperty.fromArray(t,e)}_setValue_fromArray_setNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(t,e){this.resolvedProperty.fromArray(t,e),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(t,e){this.bind(),this.getValue(t,e)}_setValue_unbound(t,e){this.bind(),this.setValue(t,e)}bind(){let t=this.node,e=this.parsedPath,n=e.objectName,s=e.propertyName,r=e.propertyIndex;if(t||(t=i.findNode(this.rootNode,e.nodeName),this.node=t),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!t){ee("PropertyBinding: No target node found for track: "+this.path+".");return}if(jr.includes(n)||jr.includes(e.objectIndex)||jr.includes(s)||jr.includes(r)){Qt("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let l=e.objectIndex;switch(n){case"materials":if(!t.material){Qt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.materials){Qt("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}t=t.material.materials;break;case"bones":if(!t.skeleton){Qt("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}t=t.skeleton.bones;for(let h=0;h<t.length;h++)if(t[h].name===l){l=h;break}break;case"map":if("map"in t){t=t.map;break}if(!t.material){Qt("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!t.material.map){Qt("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}t=t.material.map;break;default:if(t[n]===void 0){Qt("PropertyBinding: Can not bind to objectName of node undefined.",this);return}t=t[n]}if(l!==void 0){if(t[l]===void 0){Qt("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,t);return}t=t[l]}}let a=t[s];if(a===void 0){let l=e.nodeName;Qt("PropertyBinding: Trying to update property for track: "+l+"."+s+" but it wasn't found.",t);return}let o=this.Versioning.None;this.targetObject=t,t.isMaterial===!0?o=this.Versioning.NeedsUpdate:t.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(r!==void 0){if(s==="morphTargetInfluences"){if(!t.geometry){Qt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!t.geometry.morphAttributes){Qt("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}t.morphTargetDictionary[r]!==void 0&&(r=t.morphTargetDictionary[r])}if(a[r]===void 0){Qt("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",t);return}c=this.BindingType.ArrayElement,this.resolvedProperty=a,this.propertyIndex=r}else a.fromArray!==void 0&&a.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=a):Array.isArray(a)?(c=this.BindingType.EntireArray,this.resolvedProperty=a):this.propertyName=s;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};De.Composite=uc;De.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};De.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};De.prototype.GetterByBindingType=[De.prototype._getValue_direct,De.prototype._getValue_array,De.prototype._getValue_arrayElement,De.prototype._getValue_toArray];De.prototype.SetterByBindingTypeAndVersioning=[[De.prototype._setValue_direct,De.prototype._setValue_direct_setNeedsUpdate,De.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[De.prototype._setValue_array,De.prototype._setValue_array_setNeedsUpdate,De.prototype._setValue_array_setMatrixWorldNeedsUpdate],[De.prototype._setValue_arrayElement,De.prototype._setValue_arrayElement_setNeedsUpdate,De.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[De.prototype._setValue_fromArray,De.prototype._setValue_fromArray_setNeedsUpdate,De.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var yg=new Float32Array(1);var fc=class{static{this.prototype.isMatrix2=!0}constructor(t,e,n,s){this.elements=[1,0,0,1],t!==void 0&&this.set(t,e,n,s)}identity(){return this.set(1,0,0,1),this}fromArray(t,e=0){for(let n=0;n<4;n++)this.elements[n]=t[n+e];return this}set(t,e,n,s){let r=this.elements;return r[0]=t,r[2]=e,r[1]=n,r[3]=s,this}};function Wc(i,t,e,n){let s=gf(n);switch(e){case Lc:return i*t;case Nc:return i*t/s.components*s.byteLength;case Oa:return i*t/s.components*s.byteLength;case Ei:return i*t*2/s.components*s.byteLength;case Ba:return i*t*2/s.components*s.byteLength;case Dc:return i*t*3/s.components*s.byteLength;case Gn:return i*t*4/s.components*s.byteLength;case za:return i*t*4/s.components*s.byteLength;case sr:case rr:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*8;case ar:case or:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case ka:case Ha:return Math.max(i,16)*Math.max(t,8)/4;case Ga:case Va:return Math.max(i,8)*Math.max(t,8)/2;case Wa:case qa:case Ya:case Za:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*8;case Xa:case cr:case Ja:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case $a:return Math.floor((i+3)/4)*Math.floor((t+3)/4)*16;case Ka:return Math.floor((i+4)/5)*Math.floor((t+3)/4)*16;case Qa:return Math.floor((i+4)/5)*Math.floor((t+4)/5)*16;case ja:return Math.floor((i+5)/6)*Math.floor((t+4)/5)*16;case to:return Math.floor((i+5)/6)*Math.floor((t+5)/6)*16;case eo:return Math.floor((i+7)/8)*Math.floor((t+4)/5)*16;case no:return Math.floor((i+7)/8)*Math.floor((t+5)/6)*16;case io:return Math.floor((i+7)/8)*Math.floor((t+7)/8)*16;case so:return Math.floor((i+9)/10)*Math.floor((t+4)/5)*16;case ro:return Math.floor((i+9)/10)*Math.floor((t+5)/6)*16;case ao:return Math.floor((i+9)/10)*Math.floor((t+7)/8)*16;case oo:return Math.floor((i+9)/10)*Math.floor((t+9)/10)*16;case co:return Math.floor((i+11)/12)*Math.floor((t+9)/10)*16;case lo:return Math.floor((i+11)/12)*Math.floor((t+11)/12)*16;case ho:case uo:case fo:return Math.ceil(i/4)*Math.ceil(t/4)*16;case po:case mo:return Math.ceil(i/4)*Math.ceil(t/4)*8;case lr:case go:return Math.ceil(i/4)*Math.ceil(t/4)*16}throw new Error(`Unable to determine texture byte length for ${e} format.`)}function gf(i){switch(i){case un:case Cc:return{byteLength:1,components:1};case bs:case Rc:case zn:return{byteLength:2,components:1};case Ua:case Fa:return{byteLength:2,components:4};case Bn:case Na:case An:return{byteLength:4,components:1};case Ic:case Pc:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?ee("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");/**
 * @license
 * Copyright 2010-2026 Three.js Authors
 * SPDX-License-Identifier: MIT
 */function nu(){let i=null,t=!1,e=null,n=null;function s(r,a){n=i.requestAnimationFrame(s),e(r,a)}return{start:function(){t!==!0&&e!==null&&i!==null&&(n=i.requestAnimationFrame(s),t=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(n),t=!1},setAnimationLoop:function(r){e=r},setContext:function(r){i=r}}}function xf(i){let t=new WeakMap;function e(c,l){let h=c.array,d=c.usage,u=h.byteLength,m=i.createBuffer();i.bindBuffer(l,m),i.bufferData(l,h,d),c.onUploadCallback();let g;if(h instanceof Float32Array)g=i.FLOAT;else if(typeof Float16Array<"u"&&h instanceof Float16Array)g=i.HALF_FLOAT;else if(h instanceof Uint16Array)g=i.UNSIGNED_SHORT;else if(h instanceof Int16Array)g=i.SHORT;else if(h instanceof Uint32Array)g=i.UNSIGNED_INT;else if(h instanceof Int32Array)g=i.INT;else if(h instanceof Int8Array)g=i.BYTE;else if(h instanceof Uint8Array)g=i.UNSIGNED_BYTE;else if(h instanceof Uint8ClampedArray)g=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+h);return{buffer:m,type:g,bytesPerElement:h.BYTES_PER_ELEMENT,version:c.version,size:u}}function n(c,l,h){let d=l.array,u=l.updateRanges;if(i.bindBuffer(h,c),u.length===0)i.bufferSubData(h,0,d);else{u.sort(s);let m=0;for(let g=1;g<u.length;g++){let x=u[m],p=u[g];p.start<=x.start+x.count+1?x.count=Math.max(x.count,p.start+p.count-x.start):(++m,u[m]=p)}u.length=m+1;for(let g=0,x=u.length;g<x;g++){let p=u[g];i.bufferSubData(h,p.start*d.BYTES_PER_ELEMENT,d,p.start,p.count)}l.clearUpdateRanges()}l.onUploadCallback()}function s(c,l){return c.start-l.start}function r(c){return c.isInterleavedBufferAttribute&&(c=c.data),t.get(c)}function a(c){c.isInterleavedBufferAttribute&&(c=c.data);let l=t.get(c);l&&(i.deleteBuffer(l.buffer),t.delete(c))}function o(c,l){if(c.isInterleavedBufferAttribute&&(c=c.data),c.isGLBufferAttribute){let d=t.get(c);(!d||d.version<c.version)&&t.set(c,{buffer:c.buffer,type:c.type,bytesPerElement:c.elementSize,version:c.version});return}let h=t.get(c);if(h===void 0)t.set(c,e(c,l));else if(h.version<c.version){if(h.size!==c.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(h.buffer,c,l),h.version=c.version}}return{get:r,remove:a,update:o}}var vf=`#ifdef USE_ALPHAHASH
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
}`,le={alphahash_fragment:vf,alphahash_pars_fragment:Mf,alphamap_fragment:yf,alphamap_pars_fragment:bf,alphatest_fragment:Sf,alphatest_pars_fragment:Tf,aomap_fragment:wf,aomap_pars_fragment:Af,batching_pars_vertex:Ef,batching_vertex:Cf,begin_vertex:Rf,beginnormal_vertex:If,bsdfs:Pf,iridescence_fragment:Lf,bumpmap_pars_fragment:Df,clipping_planes_fragment:Nf,clipping_planes_pars_fragment:Uf,clipping_planes_pars_vertex:Ff,clipping_planes_vertex:Of,color_fragment:Bf,color_pars_fragment:zf,color_pars_vertex:Gf,color_vertex:kf,common:Vf,defaultnormal_vertex:Hf,displacementmap_pars_vertex:Wf,displacementmap_vertex:qf,emissivemap_fragment:Xf,emissivemap_pars_fragment:Yf,colorspace_fragment:Zf,colorspace_pars_fragment:Jf,envmap_fragment:$f,envmap_common_pars_fragment:Kf,envmap_pars_fragment:Qf,envmap_pars_vertex:jf,envmap_physical_pars_fragment:hd,envmap_vertex:td,fog_vertex:ed,fog_pars_vertex:nd,fog_fragment:id,fog_pars_fragment:sd,gradientmap_pars_fragment:rd,lightmap_pars_fragment:ad,lights_lambert_fragment:od,lights_lambert_pars_fragment:cd,lights_pars_begin:ld,lights_toon_fragment:ud,lights_toon_pars_fragment:fd,lights_phong_fragment:dd,lights_phong_pars_fragment:pd,lights_physical_fragment:md,lights_physical_pars_fragment:gd,lights_fragment_begin:_d,lights_fragment_maps:xd,lights_fragment_end:vd,lightprobes_pars_fragment:Md,logdepthbuf_fragment:yd,logdepthbuf_pars_fragment:bd,logdepthbuf_pars_vertex:Sd,logdepthbuf_vertex:Td,map_fragment:wd,map_pars_fragment:Ad,map_particle_fragment:Ed,map_particle_pars_fragment:Cd,metalnessmap_fragment:Rd,metalnessmap_pars_fragment:Id,morphinstance_vertex:Pd,morphcolor_vertex:Ld,morphnormal_vertex:Dd,morphtarget_pars_vertex:Nd,morphtarget_vertex:Ud,normal_fragment_begin:Fd,normal_fragment_maps:Od,normal_pars_fragment:Bd,normal_pars_vertex:zd,normal_vertex:Gd,normalmap_pars_fragment:kd,clearcoat_normal_fragment_begin:Vd,clearcoat_normal_fragment_maps:Hd,clearcoat_pars_fragment:Wd,iridescence_pars_fragment:qd,opaque_fragment:Xd,packing:Yd,premultiplied_alpha_fragment:Zd,project_vertex:Jd,dithering_fragment:$d,dithering_pars_fragment:Kd,roughnessmap_fragment:Qd,roughnessmap_pars_fragment:jd,shadowmap_pars_fragment:tp,shadowmap_pars_vertex:ep,shadowmap_vertex:np,shadowmask_pars_fragment:ip,skinbase_vertex:sp,skinning_pars_vertex:rp,skinning_vertex:ap,skinnormal_vertex:op,specularmap_fragment:cp,specularmap_pars_fragment:lp,tonemapping_fragment:hp,tonemapping_pars_fragment:up,transmission_fragment:fp,transmission_pars_fragment:dp,uv_pars_fragment:pp,uv_pars_vertex:mp,uv_vertex:gp,worldpos_vertex:_p,background_vert:xp,background_frag:vp,backgroundCube_vert:Mp,backgroundCube_frag:yp,cube_vert:bp,cube_frag:Sp,depth_vert:Tp,depth_frag:wp,distance_vert:Ap,distance_frag:Ep,equirect_vert:Cp,equirect_frag:Rp,linedashed_vert:Ip,linedashed_frag:Pp,meshbasic_vert:Lp,meshbasic_frag:Dp,meshlambert_vert:Np,meshlambert_frag:Up,meshmatcap_vert:Fp,meshmatcap_frag:Op,meshnormal_vert:Bp,meshnormal_frag:zp,meshphong_vert:Gp,meshphong_frag:kp,meshphysical_vert:Vp,meshphysical_frag:Hp,meshtoon_vert:Wp,meshtoon_frag:qp,points_vert:Xp,points_frag:Yp,shadow_vert:Zp,shadow_frag:Jp,sprite_vert:$p,sprite_frag:Kp},dr=class extends _n{constructor(t=1,e={}){super(t,t,e),this.isWebGLCubeRenderTarget=!0;let n={width:t,height:t,depth:1},s=[n,n,n,n,n,n];this.texture=new Xs(s),this._setTextureOptions(e),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(t,e){this.texture.type=e.type,this.texture.colorSpace=e.colorSpace,this.texture.generateMipmaps=e.generateMipmaps,this.texture.minFilter=e.minFilter,this.texture.magFilter=e.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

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
			`},s=new _s(5,5,5),r=new Zn({name:"CubemapFromEquirect",uniforms:Wi(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:Je,blending:ki});r.uniforms.tEquirect.value=e;let a=new ne(s,r),o=e.minFilter;return e.minFilter===li&&(e.minFilter=Ve),new vs(1,10,this).update(t,a),e.minFilter=o,a.geometry.dispose(),a.material.dispose(),this}clear(t,e=!0,n=!0,s=!0){let r=t.getRenderTarget();for(let a=0;a<6;a++)t.setRenderTarget(this,a),t.clear(e,n,s);t.setRenderTarget(r)}},yo=class{constructor(t,e){this._renderer=t,this._name=e,this._cubeCamera=new vs(1,10,null),this._boxMesh=new ne(new _s(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(t,e){let n;return t.mapping===ci||t.mapping===Ai?(this._cubemapMaterial===null&&(this._cubemapMaterial=Fh(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=t.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=Uh(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=t,this.render(e,0,n),e}render(t,e,n){let s=this._boxMesh,r=this._cubeCamera;s.material=n,r.renderTarget=t,r.activeMipmapLevel=e;let a=t.width>>e;t.viewport.set(0,0,a,a),r.update(this._renderer,s),t.viewport.set(0,0,t.width,t.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=Fh(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=Uh(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(t){this._boxMesh.material=t,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function bo(i,t,e){return new dr(i,{minFilter:li,generateMipmaps:t,type:zn,colorSpace:Fn,depthBuffer:e})}function Ts(i,t,e){return new Zn({name:i,uniforms:t,vertexShader:le.cube_vert,fragmentShader:e,side:Je,blending:ki,depthTest:!1,depthWrite:!1})}function Uh(i){return Ts(i+"EquirectangularToCubemap",{envMap:{value:null}},`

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
	`)}function Fh(i){return Ts(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var Qp=256,Oh=256,jp=512,Yc=class{constructor(t){this._cubeMapGenerator=new yo(t,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(t,e,n=null){let s=e*9-1,r=(s<0?Math.max(s+1,0):Math.pow(2,s))/64,a=Math.min(Math.max(xo(6/r),16),Qp),o=Math.min(2*a,Oh),c=2/o,l=2/a,h=Math.max(Math.sqrt(Math.max(r*r-l*l/3-c*c/6,0)),.25*l);n!==null&&n.width!==a&&(n.dispose(),n=null),n===null&&(n=bo(a,!1,!1),n.texture.minFilter=Ve);let d=this._getSourceTarget(t);this._blurMaterial===null&&(this._blurMaterial=tm());let u=this._blurMaterial.uniforms;return u.envMap.value=d.texture,u.falloff.value=-.5/(h*h),u.level.value=Math.log2(d.width/o),u.sourceSize.value=o,u.radius.value=a>16?Math.ceil(4*h/c):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(t){let e=t.image,s=t.mapping===ci||t.mapping===Ai?e[0].width||e[0].image.width:e.width/8,r=Math.min(Math.max(xo(s),Oh),jp);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=bo(r,!0,!1)),this._cubeMapGenerator.fromTexture(t,this._sourceTarget),this._sourceTarget}};function tm(){return Ts("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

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
	`)}var Pt={common:{diffuse:{value:new se(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new ie},alphaMap:{value:null},alphaMapTransform:{value:new ie},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new ie}},envmap:{envMap:{value:null},envMapRotation:{value:new ie},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new ie}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new ie}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new ie},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new ie},normalScale:{value:new fe(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new ie},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new ie}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new ie}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new ie}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new se(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new se(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new ie},alphaTest:{value:0},uvTransform:{value:new ie}},sprite:{diffuse:{value:new se(16777215)},opacity:{value:1},center:{value:new fe(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new ie},alphaMap:{value:null},alphaMapTransform:{value:new ie},alphaTest:{value:0}}},Qn={basic:{uniforms:tn([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.fog]),vertexShader:le.meshbasic_vert,fragmentShader:le.meshbasic_frag},lambert:{uniforms:tn([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,Pt.lights,{emissive:{value:new se(0)},envMapIntensity:{value:1}}]),vertexShader:le.meshlambert_vert,fragmentShader:le.meshlambert_frag},phong:{uniforms:tn([Pt.common,Pt.specularmap,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,Pt.lights,{emissive:{value:new se(0)},specular:{value:new se(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:le.meshphong_vert,fragmentShader:le.meshphong_frag},standard:{uniforms:tn([Pt.common,Pt.envmap,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.roughnessmap,Pt.metalnessmap,Pt.fog,Pt.lights,{emissive:{value:new se(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:le.meshphysical_vert,fragmentShader:le.meshphysical_frag},toon:{uniforms:tn([Pt.common,Pt.aomap,Pt.lightmap,Pt.emissivemap,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.gradientmap,Pt.fog,Pt.lights,{emissive:{value:new se(0)}}]),vertexShader:le.meshtoon_vert,fragmentShader:le.meshtoon_frag},matcap:{uniforms:tn([Pt.common,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,Pt.fog,{matcap:{value:null}}]),vertexShader:le.meshmatcap_vert,fragmentShader:le.meshmatcap_frag},points:{uniforms:tn([Pt.points,Pt.fog]),vertexShader:le.points_vert,fragmentShader:le.points_frag},dashed:{uniforms:tn([Pt.common,Pt.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:le.linedashed_vert,fragmentShader:le.linedashed_frag},depth:{uniforms:tn([Pt.common,Pt.displacementmap]),vertexShader:le.depth_vert,fragmentShader:le.depth_frag},normal:{uniforms:tn([Pt.common,Pt.bumpmap,Pt.normalmap,Pt.displacementmap,{opacity:{value:1}}]),vertexShader:le.meshnormal_vert,fragmentShader:le.meshnormal_frag},sprite:{uniforms:tn([Pt.sprite,Pt.fog]),vertexShader:le.sprite_vert,fragmentShader:le.sprite_frag},background:{uniforms:{uvTransform:{value:new ie},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:le.background_vert,fragmentShader:le.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new ie}},vertexShader:le.backgroundCube_vert,fragmentShader:le.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:le.cube_vert,fragmentShader:le.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:le.equirect_vert,fragmentShader:le.equirect_frag},distance:{uniforms:tn([Pt.common,Pt.displacementmap,{referencePosition:{value:new J},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:le.distance_vert,fragmentShader:le.distance_frag},shadow:{uniforms:tn([Pt.lights,Pt.fog,{color:{value:new se(0)},opacity:{value:1}}]),vertexShader:le.shadow_vert,fragmentShader:le.shadow_frag}};Qn.physical={uniforms:tn([Qn.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new ie},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new ie},clearcoatNormalScale:{value:new fe(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new ie},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new ie},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new ie},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new ie},sheen:{value:0},sheenColor:{value:new se(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new ie},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new ie},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new ie},transmissionSamplerSize:{value:new fe},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new ie},attenuationDistance:{value:0},attenuationColor:{value:new se(0)},specularColor:{value:new se(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new ie},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new ie},anisotropyVector:{value:new fe},anisotropyMap:{value:null},anisotropyMapTransform:{value:new ie}}]),vertexShader:le.meshphysical_vert,fragmentShader:le.meshphysical_frag};var vo={r:0,b:0,g:0},em=new Ce,iu=new ie;iu.set(-1,0,0,0,1,0,0,0,1);function nm(i,t,e,n,s,r){let a=new se(0),o=s===!0?0:1,c,l,h=null,d=0,u=null,m=new WeakMap,g=null;function x(C){let T=C.isScene===!0?C.background:null;if(T&&T.isTexture){let _=T.mapping;(_===ci||_===Ai||_===nr||_===ir)&&C.backgroundBlurriness>0&&T.isPMREMTexture===!1?T=p(C):T=t.get(T)}return T}function p(C){let T=C.background,_=m.get(C);_===void 0&&(_={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){_.texture.removeEventListener("dispose",_.onTextureDispose),_.texture=null,_.renderTarget.dispose(),_.renderTarget=null}},m.set(C,_));let E=C.backgroundBlurriness;if(_.texture!==T||_.version!==T.pmremVersion||_.blurriness!==E){let V=T.image;if(!(V&&(T.isCubeTexture===!0?V.length===6&&V.includes(void 0)===!1:V.height>0)))return null;g===null&&(g=new Yc(i)),_.renderTarget=g.fromTexture(T,E,_.renderTarget),_.texture!==T&&(_.texture!==null&&_.texture.removeEventListener("dispose",_.onTextureDispose),T.addEventListener("dispose",_.onTextureDispose),_.texture=T),_.version=T.pmremVersion,_.blurriness=E}return _.renderTarget.texture}function f(C){let T=!1,_=x(C);_===null?A(a,o):_&&_.isColor&&(A(_,1),T=!0);let E=i.xr.getEnvironmentBlendMode();E==="additive"?e.buffers.color.setClear(0,0,0,1,r):E==="alpha-blend"&&e.buffers.color.setClear(0,0,0,0,r),(i.autoClear||T)&&(e.buffers.depth.setTest(!0),e.buffers.depth.setMask(!0),e.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function M(C,T){let _=x(T);_&&_.isCubeTexture?(l===void 0&&(l=new ne(new _s(1,1,1),new Zn({name:"BackgroundCubeMaterial",uniforms:Wi(Qn.backgroundCube.uniforms),vertexShader:Qn.backgroundCube.vertexShader,fragmentShader:Qn.backgroundCube.fragmentShader,side:Je,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),l.geometry.deleteAttribute("uv"),l.onBeforeRender=function(E,V,B){this.matrixWorld.copyPosition(B.matrixWorld)},Object.defineProperty(l.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(l)),l.material.uniforms.envMap.value=_,l.material.uniforms.backgroundBlurriness.value=T.backgroundBlurriness,l.material.uniforms.backgroundIntensity.value=T.backgroundIntensity,l.material.uniforms.backgroundRotation.value.setFromMatrix4(em.makeRotationFromEuler(T.backgroundRotation)).transpose(),_.isRenderTargetTexture===!1&&l.material.uniforms.backgroundRotation.value.premultiply(iu),l.material.toneMapped=ve.getTransfer(_.colorSpace)!==we,(h!==_||d!==_.version||u!==i.toneMapping)&&(l.material.needsUpdate=!0,h=_,d=_.version,u=i.toneMapping),l.layers.enableAll(),C.unshift(l,l.geometry,l.material,0,0,null)):_&&_.isTexture&&(c===void 0&&(c=new ne(new Js(2,2),new Zn({name:"BackgroundMaterial",uniforms:Wi(Qn.background.uniforms),vertexShader:Qn.background.vertexShader,fragmentShader:Qn.background.fragmentShader,side:On,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(c)),c.material.uniforms.t2D.value=_,c.material.uniforms.backgroundIntensity.value=T.backgroundIntensity,c.material.toneMapped=ve.getTransfer(_.colorSpace)!==we,_.matrixAutoUpdate===!0&&_.updateMatrix(),c.material.uniforms.uvTransform.value.copy(_.matrix),(h!==_||d!==_.version||u!==i.toneMapping)&&(c.material.needsUpdate=!0,h=_,d=_.version,u=i.toneMapping),c.layers.enableAll(),C.unshift(c,c.geometry,c.material,0,0,null))}function A(C,T){C.getRGB(vo,kc(i)),e.buffers.color.setClear(vo.r,vo.g,vo.b,T,r)}function y(){l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),m=new WeakMap,g!==null&&(g.dispose(),g=null)}return{getClearColor:function(){return a},setClearColor:function(C,T=1){a.set(C),o=T,A(a,o)},getClearAlpha:function(){return o},setClearAlpha:function(C){o=C,A(a,o)},render:f,addToRenderList:M,dispose:y}}function im(i,t){let e=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},s=u(null),r=s,a=!1;function o(F,P,S,w,R){let L=!1,O=d(F,w,S,P);r!==O&&(r=O,l(r.object)),L=m(F,w,S,R),L&&g(F,w,S,R),R!==null&&t.update(R,i.ELEMENT_ARRAY_BUFFER),(L||a)&&(a=!1,y(F,P,S,w),R!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,t.get(R).buffer))}function c(){return i.createVertexArray()}function l(F){return i.bindVertexArray(F)}function h(F){return i.deleteVertexArray(F)}function d(F,P,S,w){let R=w.wireframe===!0,L=n[P.id];L===void 0&&(L={},n[P.id]=L);let O=F.isInstancedMesh===!0?F.id:0,k=L[O];k===void 0&&(k={},L[O]=k);let N=k[S.id];N===void 0&&(N={},k[S.id]=N);let z=N[R];return z===void 0&&(z=u(c()),N[R]=z),z}function u(F){let P=[],S=[],w=[];for(let R=0;R<e;R++)P[R]=0,S[R]=0,w[R]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:P,enabledAttributes:S,attributeDivisors:w,object:F,attributes:{},index:null}}function m(F,P,S,w){let R=r.attributes,L=P.attributes,O=0,k=S.getAttributes();for(let N in k)if(k[N].location>=0){let Y=R[N],j=L[N];if(j===void 0&&(N==="instanceMatrix"&&F.instanceMatrix&&(j=F.instanceMatrix),N==="instanceColor"&&F.instanceColor&&(j=F.instanceColor)),Y===void 0||Y.attribute!==j||j&&Y.data!==j.data)return!0;O++}return r.attributesNum!==O||r.index!==w}function g(F,P,S,w){let R={},L=P.attributes,O=0,k=S.getAttributes();for(let N in k)if(k[N].location>=0){let Y=L[N];Y===void 0&&(N==="instanceMatrix"&&F.instanceMatrix&&(Y=F.instanceMatrix),N==="instanceColor"&&F.instanceColor&&(Y=F.instanceColor));let j={};j.attribute=Y,Y&&Y.data&&(j.data=Y.data),R[N]=j,O++}r.attributes=R,r.attributesNum=O,r.index=w}function x(){let F=r.newAttributes;for(let P=0,S=F.length;P<S;P++)F[P]=0}function p(F){f(F,0)}function f(F,P){let S=r.newAttributes,w=r.enabledAttributes,R=r.attributeDivisors;S[F]=1,w[F]===0&&(i.enableVertexAttribArray(F),w[F]=1),R[F]!==P&&(i.vertexAttribDivisor(F,P),R[F]=P)}function M(){let F=r.newAttributes,P=r.enabledAttributes;for(let S=0,w=P.length;S<w;S++)P[S]!==F[S]&&(i.disableVertexAttribArray(S),P[S]=0)}function A(F,P,S,w,R,L,O){O===!0?i.vertexAttribIPointer(F,P,S,R,L):i.vertexAttribPointer(F,P,S,w,R,L)}function y(F,P,S,w){x();let R=w.attributes,L=S.getAttributes(),O=P.defaultAttributeValues;for(let k in L){let N=L[k];if(N.location>=0){let z=R[k];if(z===void 0&&(k==="instanceMatrix"&&F.instanceMatrix&&(z=F.instanceMatrix),k==="instanceColor"&&F.instanceColor&&(z=F.instanceColor)),z!==void 0){let Y=z.normalized,j=z.itemSize,dt=t.get(z);if(dt===void 0)continue;let U=dt.buffer,W=dt.type,q=dt.bytesPerElement,et=W===i.INT||W===i.UNSIGNED_INT||z.gpuType===Na;if(z.isInterleavedBufferAttribute){let nt=z.data,ot=nt.isInterleavedBuffer===!0?nt.stride:nt.itemSize,ct=z.offset;if(nt.isInstancedInterleavedBuffer||nt.isInstancedBufferAttribute){for(let ht=0;ht<N.locationSize;ht++)f(N.location+ht,nt.meshPerAttribute);F.isInstancedMesh!==!0&&w._maxInstanceCount===void 0&&(w._maxInstanceCount=nt.meshPerAttribute*nt.count)}else for(let ht=0;ht<N.locationSize;ht++)p(N.location+ht);i.bindBuffer(i.ARRAY_BUFFER,U);for(let ht=0;ht<N.locationSize;ht++)A(N.location+ht,j/N.locationSize,W,Y,ot*q,(ct+j/N.locationSize*ht)*q,et)}else{if(z.isInstancedBufferAttribute){for(let nt=0;nt<N.locationSize;nt++)f(N.location+nt,z.meshPerAttribute);F.isInstancedMesh!==!0&&w._maxInstanceCount===void 0&&(w._maxInstanceCount=z.meshPerAttribute*z.count)}else for(let nt=0;nt<N.locationSize;nt++)p(N.location+nt);i.bindBuffer(i.ARRAY_BUFFER,U);for(let nt=0;nt<N.locationSize;nt++)A(N.location+nt,j/N.locationSize,W,Y,j*q,j/N.locationSize*nt*q,et)}}else if(O!==void 0){let Y=O[k];if(Y!==void 0)switch(Y.length){case 2:i.vertexAttrib2fv(N.location,Y);break;case 3:i.vertexAttrib3fv(N.location,Y);break;case 4:i.vertexAttrib4fv(N.location,Y);break;default:i.vertexAttrib1fv(N.location,Y)}}}}M()}function C(){V();for(let F in n){let P=n[F];for(let S in P){let w=P[S];for(let R in w){let L=w[R];for(let O in L)h(L[O].object),delete L[O];delete w[R]}}delete n[F]}}function T(F){if(n[F.id]===void 0)return;let P=n[F.id];for(let S in P){let w=P[S];for(let R in w){let L=w[R];for(let O in L)h(L[O].object),delete L[O];delete w[R]}}delete n[F.id]}function _(F){for(let P in n){let S=n[P];for(let w in S){let R=S[w];if(R[F.id]===void 0)continue;let L=R[F.id];for(let O in L)h(L[O].object),delete L[O];delete R[F.id]}}}function E(F){for(let P in n){let S=n[P],w=F.isInstancedMesh===!0?F.id:0,R=S[w];if(R!==void 0){for(let L in R){let O=R[L];for(let k in O)h(O[k].object),delete O[k];delete R[L]}delete S[w],Object.keys(S).length===0&&delete n[P]}}}function V(){B(),a=!0,r!==s&&(r=s,l(r.object))}function B(){s.geometry=null,s.program=null,s.wireframe=!1}return{setup:o,reset:V,resetDefaultState:B,dispose:C,releaseStatesOfGeometry:T,releaseStatesOfObject:E,releaseStatesOfProgram:_,initAttributes:x,enableAttribute:p,disableUnusedAttributes:M}}function sm(i,t,e){let n;function s(c){n=c}function r(c,l){i.drawArrays(n,c,l),e.update(l,n,1)}function a(c,l,h){h!==0&&(i.drawArraysInstanced(n,c,l,h),e.update(l,n,h))}function o(c,l,h){if(h===0)return;t.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,c,0,l,0,h);let u=0;for(let m=0;m<h;m++)u+=l[m];e.update(u,n,1)}this.setMode=s,this.render=r,this.renderInstances=a,this.renderMultiDraw=o}function rm(i,t,e,n){let s;function r(){if(s!==void 0)return s;if(t.has("EXT_texture_filter_anisotropic")===!0){let _=t.get("EXT_texture_filter_anisotropic");s=i.getParameter(_.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else s=0;return s}function a(_){return!(_!==Gn&&n.convert(_)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(_){let E=_===zn&&(t.has("EXT_color_buffer_half_float")||t.has("EXT_color_buffer_float"));return!(_!==un&&_!==An&&!E&&n.convert(_)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function c(_){if(_==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";_="mediump"}return _==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let l=e.precision!==void 0?e.precision:"highp",h=c(l);h!==l&&(ee("WebGLRenderer:",l,"not supported, using",h,"instead."),l=h);let d=e.reversedDepthBuffer===!0&&t.has("EXT_clip_control"),u=e.logarithmicDepthBuffer===!0&&d===!1;e.reversedDepthBuffer===!0&&d===!1&&ee("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),e.logarithmicDepthBuffer===!0&&d===!0&&ee("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let m=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),g=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),x=i.getParameter(i.MAX_TEXTURE_SIZE),p=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),f=i.getParameter(i.MAX_VERTEX_ATTRIBS),M=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),A=i.getParameter(i.MAX_VARYING_VECTORS),y=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),C=i.getParameter(i.MAX_SAMPLES),T=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:c,textureFormatReadable:a,textureTypeReadable:o,precision:l,logarithmicDepthBuffer:u,reversedDepthBuffer:d,maxTextures:m,maxVertexTextures:g,maxTextureSize:x,maxCubemapSize:p,maxAttributes:f,maxVertexUniforms:M,maxVaryings:A,maxFragmentUniforms:y,maxSamples:C,samples:T}}function am(i){let t=this,e=null,n=0,s=!1,r=!1,a=new Un,o=new ie,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(d,u){let m=d.length!==0||u||n!==0||s;return s=u,n=d.length,m},this.beginShadows=function(){r=!0,h(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(d,u){e=h(d,u,0)},this.setState=function(d,u,m){let g=d.clippingPlanes,x=d.clipIntersection,p=d.clipShadows,f=i.get(d);if(!s||g===null||g.length===0||r&&!p)r?h(null):l();else{let M=r?0:n,A=M*4,y=f.clippingState||null;c.value=y,y=h(g,u,A,m);for(let C=0;C!==A;++C)y[C]=e[C];f.clippingState=y,this.numIntersection=x?this.numPlanes:0,this.numPlanes+=M}};function l(){c.value!==e&&(c.value=e,c.needsUpdate=n>0),t.numPlanes=n,t.numIntersection=0}function h(d,u,m,g){let x=d!==null?d.length:0,p=null;if(x!==0){if(p=c.value,g!==!0||p===null){let f=m+x*4,M=u.matrixWorldInverse;o.getNormalMatrix(M),(p===null||p.length<f)&&(p=new Float32Array(f));for(let A=0,y=m;A!==x;++A,y+=4)a.copy(d[A]).applyMatrix4(M,o),a.normal.toArray(p,y),p[y+3]=a.constant}c.value=p,c.needsUpdate=!0}return t.numPlanes=x,t.numIntersection=0,p}}var Bh=256,om=3,cm=20,su=256,ru=16,lm=3,hm=new J,um=new se,So=class i{constructor(t){this._renderer=t,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new yo(t,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(t,e=0,n=.1,s=100,r={}){let{size:a=256,position:o=hm}=r,c=this._renderer;this._setSize(a);let l=this._allocateTarget(),h=this._getSourceTarget(!0);e>0&&(h.texture.mipmapsAutoUpdate=!1);let d=c.autoClear,u=c.autoClearColor,m=c.autoClearDepth,g=c.autoClearStencil,x=t.background;c.autoClear=!0,c.autoClearColor=!0,c.autoClearDepth=!0,c.autoClearStencil=!0,x===null&&(t.background=c.getClearColor(um));let p=new vs(n,s,h);return p.position.copy(o),p.update(c,t),c.autoClear=d,c.autoClearColor=u,c.autoClearDepth=m,c.autoClearStencil=g,t.background=x,e>0&&(h.texture.mipmapsAutoUpdate=!0,this._blur(l,e)),this._applyPMREM(l),l}fromEquirectangular(t,e=null){return this._fromTexture(t,e)}fromCubemap(t,e=null){return this._fromTexture(t,e)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(t,e){return e>0?1-Math.sqrt(1-t/e):0}_setSize(t){this._cubeSize=Math.max(Bh,xo(t))}_fromTexture(t,e){t.mapping===ci||t.mapping===Ai?this._setSize(t.image.length===0?Bh:t.image[0].width||t.image[0].image.width):this._setSize(t.image.width/4);let n=e||this._allocateTarget();return this._cubeMapGenerator.fromTexture(t,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let t=this._cubeSize,e=bo(t,!1,!1),n=Math.log2(t)-om;for(let s=0;s<=n;s++)e.texture.mipmaps.push({width:t>>s,height:t>>s});return e.texture.name="PMREM",e.texture.isPMREMTexture=!0,e}_getSourceTarget(t=!1){let e=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==e||t&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=bo(e,!0,t)),this._sourceTarget}_applyPMREM(t){this._ggxMaterial===null&&(this._ggxMaterial=fm(),this._integrationMaterial=dm());let e=this._cubeSize,n=t.texture.mipmaps.length-1,s=this._ggxMaterial.uniforms;s.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(e/ru);for(let a=0;a<=n;a++){let o=i.lodToRoughness(a,n);if(a>n-lm)r.roughness.value=o,this._cubeMapGenerator.render(t,a,this._integrationMaterial);else{let c=o>0?Math.log2(e)+.5*Math.log2(6/(su*Math.pow(o,4)))+.5:0;s.roughness.value=o,s.lodBias.value=c,this._cubeMapGenerator.render(t,a,this._ggxMaterial)}}}_blur(t,e){this._blurMaterial===null&&(this._blurMaterial=pm());let n=this._blurMaterial,s=n.uniforms,r=this._sourceTarget;s.sigma.value=Math.min(e,Math.PI)/Math.SQRT2,s.envMap.value=r.texture,this._cubeMapGenerator.render(t,0,n),s.envMap.value=t.texture,this._cubeMapGenerator.render(r,0,n)}};function fm(){return Ts("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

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
	`)}function dm(){return Ts("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:ru}},`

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
	`)}function pm(){return Ts("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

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
	`)}function mm(i){let t=new WeakMap,e=new WeakMap,n=null;function s(u,m=!1){return u==null?null:m?a(u):r(u)}function r(u){if(u&&u.isTexture){let m=u.mapping;if(m===nr||m===ir)if(t.has(u)){let g=t.get(u).texture;return o(g,u.mapping)}else{let g=u.image;if(g&&g.height>0){let x=new dr(g.height);return x.fromEquirectangularTexture(i,u),t.set(u,x),u.addEventListener("dispose",l),o(x.texture,u.mapping)}else return null}}return u}function a(u){if(u&&u.isTexture&&u.isPMREMTexture!==!0){let m=u.mapping,g=m===nr||m===ir,x=m===ci||m===Ai;if(g||x){let p=e.get(u),f=p!==void 0?p.texture.pmremVersion:0;if(u.isRenderTargetTexture&&u.pmremVersion!==f)return n===null&&(n=new So(i)),p=g?n.fromEquirectangular(u,p):n.fromCubemap(u,p),p.texture.pmremVersion=u.pmremVersion,e.set(u,p),p.texture;if(p!==void 0)return p.texture;{let M=u.image;return g&&M&&M.height>0||x&&M&&c(M)?(n===null&&(n=new So(i)),p=g?n.fromEquirectangular(u):n.fromCubemap(u),p.texture.pmremVersion=u.pmremVersion,e.set(u,p),u.addEventListener("dispose",h),p.texture):null}}}return u}function o(u,m){return m===nr?u.mapping=ci:m===ir&&(u.mapping=Ai),u}function c(u){let m=0,g=6;for(let x=0;x<g;x++)u[x]!==void 0&&m++;return m===g}function l(u){let m=u.target;m.removeEventListener("dispose",l);let g=t.get(m);g!==void 0&&(t.delete(m),g.dispose())}function h(u){let m=u.target;m.removeEventListener("dispose",h);let g=e.get(m);g!==void 0&&(e.delete(m),g.dispose())}function d(){t=new WeakMap,e=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:s,dispose:d}}function gm(i){let t={};function e(n){if(t[n]!==void 0)return t[n];let s=i.getExtension(n);return t[n]=s,s}return{has:function(n){return e(n)!==null},init:function(){e("EXT_color_buffer_float"),e("WEBGL_clip_cull_distance"),e("OES_texture_float_linear"),e("EXT_color_buffer_half_float"),e("WEBGL_multisampled_render_to_texture"),e("WEBGL_render_shared_exponent")},get:function(n){let s=e(n);return s===null&&Tn("WebGLRenderer: "+n+" extension not supported."),s}}}function _m(i,t,e,n){let s={},r=new WeakMap,a=new FinalizationRegistry(g=>delete s[g]);function o(g){c(g.target)}function c(g){g.index!==null&&t.remove(g.index);for(let p in g.attributes)t.remove(g.attributes[p]);g.removeEventListener("dispose",o),delete s[g.id],a.unregister(g);let x=r.get(g);x&&(t.remove(x),r.delete(g)),n.releaseStatesOfGeometry(g),g.isInstancedBufferGeometry===!0&&delete g._maxInstanceCount,e.memory.geometries--}function l(g,x){return s[x.id]!==void 0||(x.addEventListener("dispose",o),s[x.id]=new WeakRef(x),a.register(x,x.id,x),e.memory.geometries++),x}function h(g){let x=g.attributes;for(let p in x)t.update(x[p],i.ARRAY_BUFFER)}function d(g){let x=g.index,p=g.attributes.position,f=0;if(p===void 0)return;let M=x!==null?x.count:p.count-1,A=p.count>=65535?qs:Ws,y=new A(Math.ceil(M/3)*6,1),C=y.array;if(x!==null){let _=x.array;f=x.version;for(let E=0,V=0;E<M;E+=3){let B=_[E+0],F=_[E+1],P=_[E+2];C[V++]=B,C[V++]=F,C[V++]=F,C[V++]=P,C[V++]=P,C[V++]=B}}else{f=p.version;for(let _=0,E=0;_<M;_+=3){let V=_+0,B=_+1,F=_+2;C[E++]=V,C[E++]=B,C[E++]=B,C[E++]=F,C[E++]=F,C[E++]=V}}y.version=f;let T=r.get(g);T&&t.remove(T),r.set(g,y)}function u(g){let x=r.get(g);if(x){let p=g.index;p!==null&&x.version<p.version&&d(g)}else d(g);return r.get(g)}function m(){for(let g in s){let x=s[g].deref();x!==void 0&&c(x)}}return{get:l,update:h,getWireframeAttribute:u,dispose:m}}function xm(i,t,e){let n;function s(d){n=d}let r,a;function o(d){r=d.type,a=d.bytesPerElement}function c(d,u){i.drawElements(n,u,r,d*a),e.update(u,n,1)}function l(d,u,m){m!==0&&(i.drawElementsInstanced(n,u,r,d*a,m),e.update(u,n,m))}function h(d,u,m){if(m===0)return;t.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,u,0,r,d,0,m);let x=0;for(let p=0;p<m;p++)x+=u[p];e.update(x,n,1)}this.setMode=s,this.setIndex=o,this.render=c,this.renderInstances=l,this.renderMultiDraw=h}function vm(i){let t={geometries:0,textures:0},e={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,a,o){switch(e.calls++,a){case i.TRIANGLES:e.triangles+=o*(r/3);break;case i.LINES:e.lines+=o*(r/2);break;case i.LINE_STRIP:e.lines+=o*(r-1);break;case i.LINE_LOOP:e.lines+=o*r;break;case i.POINTS:e.points+=o*r;break;default:Qt("WebGLInfo: Unknown draw mode:",a);break}}function s(){e.calls=0,e.triangles=0,e.points=0,e.lines=0}return{memory:t,render:e,programs:null,autoReset:!0,reset:s,update:n}}function Mm(i,t,e){let n=new WeakMap,s=new Re;function r(a,o,c){let l=a.morphTargetInfluences,h=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,d=h!==void 0?h.length:0,u=n.get(o);if(u===void 0||u.count!==d){let V=function(){_.dispose(),n.delete(o),o.removeEventListener("dispose",V)};u!==void 0&&u.texture.dispose();let m=o.morphAttributes.position!==void 0,g=o.morphAttributes.normal!==void 0,x=o.morphAttributes.color!==void 0,p=o.morphAttributes.position||[],f=o.morphAttributes.normal||[],M=o.morphAttributes.color||[],A=0;m===!0&&(A=1),g===!0&&(A=2),x===!0&&(A=3);let y=o.attributes.position.count*A,C=1;y>t.maxTextureSize&&(C=Math.ceil(y/t.maxTextureSize),y=t.maxTextureSize);let T=new Float32Array(y*C*4*d),_=new Gs(T,y,C,d);_.type=An,_.needsUpdate=!0;let E=A*4;for(let B=0;B<d;B++){let F=p[B],P=f[B],S=M[B],w=y*C*4*B;for(let R=0;R<F.count;R++){let L=R*E;m===!0&&(s.fromBufferAttribute(F,R),T[w+L+0]=s.x,T[w+L+1]=s.y,T[w+L+2]=s.z,T[w+L+3]=0),g===!0&&(s.fromBufferAttribute(P,R),T[w+L+4]=s.x,T[w+L+5]=s.y,T[w+L+6]=s.z,T[w+L+7]=0),x===!0&&(s.fromBufferAttribute(S,R),T[w+L+8]=s.x,T[w+L+9]=s.y,T[w+L+10]=s.z,T[w+L+11]=S.itemSize===4?s.w:1)}}u={count:d,texture:_,size:new fe(y,C)},n.set(o,u),o.addEventListener("dispose",V)}if(a.isInstancedMesh===!0&&a.morphTexture!==null)c.getUniforms().setValue(i,"morphTexture",a.morphTexture,e);else{let m=0;for(let x=0;x<l.length;x++)m+=l[x];let g=o.morphTargetsRelative?1:1-m;c.getUniforms().setValue(i,"morphTargetBaseInfluence",g),c.getUniforms().setValue(i,"morphTargetInfluences",l)}c.getUniforms().setValue(i,"morphTargetsTexture",u.texture,e),c.getUniforms().setValue(i,"morphTargetsTextureSize",u.size)}return{update:r}}function ym(i,t,e,n,s){let r=new WeakMap;function a(l){let h=s.render.frame,d=l.geometry,u=t.get(l,d);if(r.get(u)!==h&&(t.update(u),r.set(u,h)),l.isInstancedMesh&&(l.hasEventListener("dispose",c)===!1&&l.addEventListener("dispose",c),r.get(l)!==h&&(e.update(l.instanceMatrix,i.ARRAY_BUFFER),l.instanceColor!==null&&e.update(l.instanceColor,i.ARRAY_BUFFER),r.set(l,h))),l.isSkinnedMesh){let m=l.skeleton;r.get(m)!==h&&(m.update(),r.set(m,h))}return u}function o(){r=new WeakMap}function c(l){let h=l.target;h.removeEventListener("dispose",c),n.releaseStatesOfObject(h),e.remove(h.instanceMatrix),h.instanceColor!==null&&e.remove(h.instanceColor)}return{update:a,dispose:o}}var bm={[Mc]:"LINEAR_TONE_MAPPING",[yc]:"REINHARD_TONE_MAPPING",[bc]:"CINEON_TONE_MAPPING",[Sc]:"ACES_FILMIC_TONE_MAPPING",[wc]:"AGX_TONE_MAPPING",[er]:"NEUTRAL_TONE_MAPPING",[Tc]:"CUSTOM_TONE_MAPPING"};function Sm(i,t,e,n,s,r){let a=new _n(t,e,{type:i,depthBuffer:s,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,c=null,l=null,h=new wn;h.setAttribute("position",new Ze([-1,3,0,-1,-1,0,3,-1,0],3)),h.setAttribute("uv",new Ze([0,2,0,0,2,0],2));let d=new _a({uniforms:{tDiffuse:{value:null}},vertexShader:`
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
			}`,depthTest:!1,depthWrite:!1}),u=new ne(h,d),m=new tr(-1,1,1,-1,0,1),g=null,x=null,p=!1,f,M=null,A=[],y=!1,C=performance.now();this.setSize=function(T,_){a.setSize(T,_),o!==null&&o.setSize(T,_),c!==null&&c.setSize(T,_);for(let E=0;E<A.length;E++){let V=A[E];V.setSize&&V.setSize(T,_)}},this.setEffects=function(T){A=T,y=A.length>0&&A[0].isRenderPass===!0;let _=a.width,E=a.height;A.length>0&&o===null&&(o=new _n(_,E,{type:zn,depthBuffer:!1,stencilBuffer:!1}),c=new _n(_,E,{type:zn,depthBuffer:!1,stencilBuffer:!1}));let V=s===!0&&A.some(B=>B.needsDepthTexture===!0);V!==(a.depthTexture!==null)&&(V===!0&&l===null&&(l=new ai(_,E),r===!0&&(l.format=$n,l.type=Hi)),a.dispose(),a.depthTexture=V?l:null,a.resolveDepthBuffer=V,a.storeMultisampledDepthBuffer=V);for(let B=0;B<A.length;B++){let F=A[B];F.setSize&&F.setSize(_,E),V&&F.needsDepthTexture===!0&&F.setDepthTexture&&F.setDepthTexture(l)}},this.begin=function(T,_){if(p||T.toneMapping===Jn&&A.length===0)return!1;if(M=_,_!==null){let E=_.width,V=_.height;(a.width!==E||a.height!==V)&&this.setSize(E,V)}return y===!1&&T.setRenderTarget(a),f=T.toneMapping,T.toneMapping=Jn,!0},this.hasRenderPass=function(){return y},this.end=function(T){T.toneMapping=f,p=!0;let _=performance.now(),E=(_-C)/1e3;C=_;let V=a,B=o;for(let F=0;F<A.length;F++){let P=A[F];P.enabled!==!1&&(P.render(T,B,V,E),P.needsSwap!==!1&&(V=B,B=B===o?c:o))}if(g!==T.outputColorSpace||x!==T.toneMapping){g=T.outputColorSpace,x=T.toneMapping,d.defines={},ve.getTransfer(g)===we&&(d.defines.SRGB_TRANSFER="");let F=bm[x];F&&(d.defines[F]=""),d.needsUpdate=!0}d.uniforms.tDiffuse.value=V.texture,T.setRenderTarget(M),T.render(u,m),M=null,p=!1},this.isCompositing=function(){return p},this.dispose=function(){a.dispose(),o!==null&&o.dispose(),c!==null&&c.dispose(),l!==null&&l.dispose(),h.dispose(),d.dispose()}}var au=new on,ou=new ai(1,1),cu=new Ys(1),lu=new Gs,hu=new pa,uu=new Xs,zh=[],Gh=[],kh=new Float32Array(16),Vh=new Float32Array(9),Hh=new Float32Array(4);function ws(i,t,e){let n=i[0];if(n<=0||n>0)return i;let s=t*e,r=zh[s];if(r===void 0&&(r=new Float32Array(s),zh[s]=r),t!==0){n.toArray(r,0);for(let a=1,o=0;a!==t;++a)o+=e,i[a].toArray(r,o)}return r}function He(i,t){if(i.length!==t.length)return!1;for(let e=0,n=i.length;e<n;e++)if(i[e]!==t[e])return!1;return!0}function We(i,t){for(let e=0,n=t.length;e<n;e++)i[e]=t[e]}function wo(i,t){let e=Gh[t];e===void 0&&(e=new Int32Array(t),Gh[t]=e);for(let n=0;n!==t;++n)e[n]=i.allocateTextureUnit();return e}function Tm(i,t){let e=this.cache;e[0]!==t&&(i.uniform1f(this.addr,t),e[0]=t)}function wm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2f(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(He(e,t))return;i.uniform2fv(this.addr,t),We(e,t)}}function Am(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3f(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else if(t.r!==void 0)(e[0]!==t.r||e[1]!==t.g||e[2]!==t.b)&&(i.uniform3f(this.addr,t.r,t.g,t.b),e[0]=t.r,e[1]=t.g,e[2]=t.b);else{if(He(e,t))return;i.uniform3fv(this.addr,t),We(e,t)}}function Em(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4f(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(He(e,t))return;i.uniform4fv(this.addr,t),We(e,t)}}function Cm(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(He(e,t))return;i.uniformMatrix2fv(this.addr,!1,t),We(e,t)}else{if(He(e,n))return;Hh.set(n),i.uniformMatrix2fv(this.addr,!1,Hh),We(e,n)}}function Rm(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(He(e,t))return;i.uniformMatrix3fv(this.addr,!1,t),We(e,t)}else{if(He(e,n))return;Vh.set(n),i.uniformMatrix3fv(this.addr,!1,Vh),We(e,n)}}function Im(i,t){let e=this.cache,n=t.elements;if(n===void 0){if(He(e,t))return;i.uniformMatrix4fv(this.addr,!1,t),We(e,t)}else{if(He(e,n))return;kh.set(n),i.uniformMatrix4fv(this.addr,!1,kh),We(e,n)}}function Pm(i,t){let e=this.cache;t=Number(t),e[0]!==t&&(i.uniform1i(this.addr,t),e[0]=t)}function Lm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2i(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(He(e,t))return;i.uniform2iv(this.addr,t),We(e,t)}}function Dm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3i(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(He(e,t))return;i.uniform3iv(this.addr,t),We(e,t)}}function Nm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4i(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(He(e,t))return;i.uniform4iv(this.addr,t),We(e,t)}}function Um(i,t){let e=this.cache;e[0]!==t&&(i.uniform1ui(this.addr,t),e[0]=t)}function Fm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y)&&(i.uniform2ui(this.addr,t.x,t.y),e[0]=t.x,e[1]=t.y);else{if(He(e,t))return;i.uniform2uiv(this.addr,t),We(e,t)}}function Om(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z)&&(i.uniform3ui(this.addr,t.x,t.y,t.z),e[0]=t.x,e[1]=t.y,e[2]=t.z);else{if(He(e,t))return;i.uniform3uiv(this.addr,t),We(e,t)}}function Bm(i,t){let e=this.cache;if(t.x!==void 0)(e[0]!==t.x||e[1]!==t.y||e[2]!==t.z||e[3]!==t.w)&&(i.uniform4ui(this.addr,t.x,t.y,t.z,t.w),e[0]=t.x,e[1]=t.y,e[2]=t.z,e[3]=t.w);else{if(He(e,t))return;i.uniform4uiv(this.addr,t),We(e,t)}}function Ao(i){return i.version===0&&(i.compareFunction=Oc,i.needsUpdate=!0),i}function zm(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_2D_SHADOW?r=Ao(ou):r=au,e.setTexture2D(t||r,s)}function Gm(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTexture3D(t||hu,s)}function km(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s);let r;this.type===i.SAMPLER_CUBE_SHADOW?r=Ao(cu):r=uu,e.setTextureCube(t||r,s)}function Vm(i,t,e){let n=this.cache,s=e.allocateTextureUnit();n[0]!==s&&(i.uniform1i(this.addr,s),n[0]=s),e.setTexture2DArray(t||lu,s)}function Hm(i){switch(i){case 5126:return Tm;case 35664:return wm;case 35665:return Am;case 35666:return Em;case 35674:return Cm;case 35675:return Rm;case 35676:return Im;case 5124:case 35670:return Pm;case 35667:case 35671:return Lm;case 35668:case 35672:return Dm;case 35669:case 35673:return Nm;case 5125:return Um;case 36294:return Fm;case 36295:return Om;case 36296:return Bm;case 35678:case 36198:case 36298:case 36306:case 35682:return zm;case 35679:case 36299:case 36307:return Gm;case 35680:case 36300:case 36308:case 36293:return km;case 36289:case 36303:case 36311:case 36292:return Vm}}function Wm(i,t){i.uniform1fv(this.addr,t)}function qm(i,t){let e=ws(t,this.size,2);i.uniform2fv(this.addr,e)}function Xm(i,t){let e=ws(t,this.size,3);i.uniform3fv(this.addr,e)}function Ym(i,t){let e=ws(t,this.size,4);i.uniform4fv(this.addr,e)}function Zm(i,t){let e=ws(t,this.size,4);i.uniformMatrix2fv(this.addr,!1,e)}function Jm(i,t){let e=ws(t,this.size,9);i.uniformMatrix3fv(this.addr,!1,e)}function $m(i,t){let e=ws(t,this.size,16);i.uniformMatrix4fv(this.addr,!1,e)}function Km(i,t){i.uniform1iv(this.addr,t)}function Qm(i,t){i.uniform2iv(this.addr,t)}function jm(i,t){i.uniform3iv(this.addr,t)}function t0(i,t){i.uniform4iv(this.addr,t)}function e0(i,t){i.uniform1uiv(this.addr,t)}function n0(i,t){i.uniform2uiv(this.addr,t)}function i0(i,t){i.uniform3uiv(this.addr,t)}function s0(i,t){i.uniform4uiv(this.addr,t)}function r0(i,t,e){let n=this.cache,s=t.length,r=wo(e,s);He(n,r)||(i.uniform1iv(this.addr,r),We(n,r));let a;this.type===i.SAMPLER_2D_SHADOW?a=Ao(ou):a=au;for(let o=0;o!==s;++o)e.setTexture2D(t[o]||a,r[o])}function a0(i,t,e){let n=this.cache,s=t.length,r=wo(e,s);He(n,r)||(i.uniform1iv(this.addr,r),We(n,r));for(let a=0;a!==s;++a)e.setTexture3D(t[a]||hu,r[a])}function o0(i,t,e){let n=this.cache,s=t.length,r=wo(e,s);He(n,r)||(i.uniform1iv(this.addr,r),We(n,r));let a;this.type===i.SAMPLER_CUBE_SHADOW?a=Ao(cu):a=uu;for(let o=0;o!==s;++o)e.setTextureCube(t[o]||a,r[o])}function c0(i,t,e){let n=this.cache,s=t.length,r=wo(e,s);He(n,r)||(i.uniform1iv(this.addr,r),We(n,r));for(let a=0;a!==s;++a)e.setTexture2DArray(t[a]||lu,r[a])}function l0(i){switch(i){case 5126:return Wm;case 35664:return qm;case 35665:return Xm;case 35666:return Ym;case 35674:return Zm;case 35675:return Jm;case 35676:return $m;case 5124:case 35670:return Km;case 35667:case 35671:return Qm;case 35668:case 35672:return jm;case 35669:case 35673:return t0;case 5125:return e0;case 36294:return n0;case 36295:return i0;case 36296:return s0;case 35678:case 36198:case 36298:case 36306:case 35682:return r0;case 35679:case 36299:case 36307:return a0;case 35680:case 36300:case 36308:case 36293:return o0;case 36289:case 36303:case 36311:case 36292:return c0}}var Zc=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.setValue=Hm(e.type)}},Jc=class{constructor(t,e,n){this.id=t,this.addr=n,this.cache=[],this.type=e.type,this.size=e.size,this.setValue=l0(e.type)}},$c=class{constructor(t){this.id=t,this.seq=[],this.map={}}setValue(t,e,n){let s=this.seq;for(let r=0,a=s.length;r!==a;++r){let o=s[r];o.setValue(t,e[o.id],n)}}},qc=/(\w+)(\])?(\[|\.)?/g;function Wh(i,t){i.seq.push(t),i.map[t.id]=t}function h0(i,t,e){let n=i.name,s=n.length;for(qc.lastIndex=0;;){let r=qc.exec(n),a=qc.lastIndex,o=r[1],c=r[2]==="]",l=r[3];if(c&&(o=o|0),l===void 0||l==="["&&a+2===s){Wh(e,l===void 0?new Zc(o,i,t):new Jc(o,i,t));break}else{let d=e.map[o];d===void 0&&(d=new $c(o),Wh(e,d)),e=d}}}var Ss=class{constructor(t,e){this.seq=[],this.map={};let n=t.getProgramParameter(e,t.ACTIVE_UNIFORMS);for(let a=0;a<n;++a){let o=t.getActiveUniform(e,a),c=t.getUniformLocation(e,o.name);h0(o,c,this)}let s=[],r=[];for(let a of this.seq)a.type===t.SAMPLER_2D_SHADOW||a.type===t.SAMPLER_CUBE_SHADOW||a.type===t.SAMPLER_2D_ARRAY_SHADOW?s.push(a):r.push(a);s.length>0&&(this.seq=s.concat(r))}setValue(t,e,n,s){let r=this.map[e];r!==void 0&&r.setValue(t,n,s)}setOptional(t,e,n){let s=e[n];s!==void 0&&this.setValue(t,n,s)}static upload(t,e,n,s){for(let r=0,a=e.length;r!==a;++r){let o=e[r],c=n[o.id];c.needsUpdate!==!1&&o.setValue(t,c.value,s)}}static seqWithValue(t,e){let n=[];for(let s=0,r=t.length;s!==r;++s){let a=t[s];a.id in e&&n.push(a)}return n}};function qh(i,t,e){let n=i.createShader(t);return i.shaderSource(n,e),i.compileShader(n),n}var u0=37297,f0=0;function d0(i,t){let e=i.split(`
`),n=[],s=Math.max(t-6,0),r=Math.min(t+6,e.length);for(let a=s;a<r;a++){let o=a+1;n.push(`${o===t?">":" "} ${o}: ${e[a]}`)}return n.join(`
`)}var Xh=new ie;function p0(i){ve._getMatrix(Xh,ve.workingColorSpace,i);let t=`mat3( ${Xh.elements.map(e=>e.toFixed(4))} )`;switch(ve.getTransfer(i)){case Bs:return[t,"LinearTransferOETF"];case we:return[t,"sRGBTransferOETF"];default:return ee("WebGLProgram: Unsupported color space: ",i),[t,"LinearTransferOETF"]}}function Yh(i,t,e){let n=i.getShaderParameter(t,i.COMPILE_STATUS),r=(i.getShaderInfoLog(t)||"").trim();if(n&&r==="")return"";let a=/ERROR: 0:(\d+)/.exec(r);if(a){let o=parseInt(a[1]);return e.toUpperCase()+`

`+r+`

`+d0(i.getShaderSource(t),o)}else return r}function m0(i,t){let e=p0(t);return[`vec4 ${i}( vec4 value ) {`,`	return ${e[1]}( vec4( ${e[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var g0={[Mc]:"Linear",[yc]:"Reinhard",[bc]:"Cineon",[Sc]:"ACESFilmic",[wc]:"AgX",[er]:"Neutral",[Tc]:"Custom"};function _0(i,t){let e=g0[t];return e===void 0?(ee("WebGLProgram: Unsupported toneMapping:",t),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+e+"ToneMapping( color ); }"}var Mo=new J;function x0(){ve.getLuminanceCoefficients(Mo);let i=Mo.x.toFixed(4),t=Mo.y.toFixed(4),e=Mo.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${t}, ${e} );`,"	return dot( weights, rgb );","}"].join(`
`)}function v0(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(fr).join(`
`)}function M0(i){let t=[];for(let e in i){let n=i[e];n!==!1&&t.push("#define "+e+" "+n)}return t.join(`
`)}function y0(i,t){let e={},n=i.getProgramParameter(t,i.ACTIVE_ATTRIBUTES);for(let s=0;s<n;s++){let r=i.getActiveAttrib(t,s),a=r.name,o=1;r.type===i.FLOAT_MAT2&&(o=2),r.type===i.FLOAT_MAT3&&(o=3),r.type===i.FLOAT_MAT4&&(o=4),e[a]={type:r.type,location:i.getAttribLocation(t,a),locationSize:o}}return e}function fr(i){return i!==""}function Zh(i,t){let e=t.numSpotLightShadows+t.numSpotLightMaps-t.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,t.numSunLights).replace(/NUM_DIR_LIGHTS/g,t.numDirLights).replace(/NUM_SPOT_LIGHTS/g,t.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,t.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,e).replace(/NUM_RECT_AREA_LIGHTS/g,t.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,t.numPointLights).replace(/NUM_HEMI_LIGHTS/g,t.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,t.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,t.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,t.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,t.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,t.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,t.numLightProbeGrids)}function Jh(i,t){return i.replace(/NUM_CLIPPING_PLANES/g,t.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,t.numClippingPlanes-t.numClipIntersection)}var b0=/^[ \t]*#include +<([\w\d./]+)>/gm;function Kc(i){return i.replace(b0,S0)}function S0(i,t){let e=le[t];if(e===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+t+">");return Kc(e)}var T0=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function $h(i){return i.replace(T0,w0)}function w0(i,t,e,n){let s="";for(let r=parseInt(t);r<parseInt(e);r++)s+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return s}function Kh(i){let t=`precision ${i.precision} float;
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
#define LOW_PRECISION`),t}var A0={[Gi]:"SHADOWMAP_TYPE_PCF",[Ms]:"SHADOWMAP_TYPE_VSM"};function E0(i){return A0[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var C0={[Ai]:"ENVMAP_MODE_REFRACTION"};function R0(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":C0[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var I0={[vc]:"ENVMAP_BLENDING_MULTIPLY",[mh]:"ENVMAP_BLENDING_MIX",[gh]:"ENVMAP_BLENDING_ADD"};function P0(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":I0[i.combine]||"ENVMAP_BLENDING_NONE"}function L0(i,t,e,n){let s=i.getContext(),r=e.defines,a=e.vertexShader,o=e.fragmentShader,c=E0(e),l=e.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",h=R0(e),d=P0(e),u=v0(e),m=M0(r),g=s.createProgram(),x,p,f=e.glslVersion?"#version "+e.glslVersion+`
`:"";e.isRawShaderMaterial?(x=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,m].filter(fr).join(`
`),x.length>0&&(x+=`
`),p=["#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,m].filter(fr).join(`
`),p.length>0&&(p+=`
`)):(x=[Kh(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,m,e.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",e.batching?"#define USE_BATCHING":"",e.batchingColor?"#define USE_BATCHING_COLOR":"",e.instancing?"#define USE_INSTANCING":"",e.instancingColor?"#define USE_INSTANCING_COLOR":"",e.instancingMorph?"#define USE_INSTANCING_MORPH":"",e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.map?"#define USE_MAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+h:"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.displacementMap?"#define USE_DISPLACEMENTMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.mapUv?"#define MAP_UV "+e.mapUv:"",e.alphaMapUv?"#define ALPHAMAP_UV "+e.alphaMapUv:"",e.lightMapUv?"#define LIGHTMAP_UV "+e.lightMapUv:"",e.aoMapUv?"#define AOMAP_UV "+e.aoMapUv:"",e.emissiveMapUv?"#define EMISSIVEMAP_UV "+e.emissiveMapUv:"",e.bumpMapUv?"#define BUMPMAP_UV "+e.bumpMapUv:"",e.normalMapUv?"#define NORMALMAP_UV "+e.normalMapUv:"",e.displacementMapUv?"#define DISPLACEMENTMAP_UV "+e.displacementMapUv:"",e.metalnessMapUv?"#define METALNESSMAP_UV "+e.metalnessMapUv:"",e.roughnessMapUv?"#define ROUGHNESSMAP_UV "+e.roughnessMapUv:"",e.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+e.anisotropyMapUv:"",e.clearcoatMapUv?"#define CLEARCOATMAP_UV "+e.clearcoatMapUv:"",e.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+e.clearcoatNormalMapUv:"",e.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+e.clearcoatRoughnessMapUv:"",e.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+e.diffuseRoughnessMapUv:"",e.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+e.iridescenceMapUv:"",e.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+e.iridescenceThicknessMapUv:"",e.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+e.sheenColorMapUv:"",e.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+e.sheenRoughnessMapUv:"",e.specularMapUv?"#define SPECULARMAP_UV "+e.specularMapUv:"",e.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+e.specularColorMapUv:"",e.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+e.specularIntensityMapUv:"",e.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+e.transmissionMapUv:"",e.thicknessMapUv?"#define THICKNESSMAP_UV "+e.thicknessMapUv:"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexNormals?"#define HAS_NORMAL":"",e.vertexColors?"#define USE_COLOR":"",e.vertexAlphas?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.flatShading?"#define FLAT_SHADED":"",e.skinning?"#define USE_SKINNING":"",e.morphTargets?"#define USE_MORPHTARGETS":"",e.morphNormals&&e.flatShading===!1?"#define USE_MORPHNORMALS":"",e.morphColors?"#define USE_MORPHCOLORS":"",e.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+e.morphTextureStride:"",e.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+e.morphTargetsCount:"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.sizeAttenuation?"#define USE_SIZEATTENUATION":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(fr).join(`
`),p=[Kh(e),"#define SHADER_TYPE "+e.shaderType,"#define SHADER_NAME "+e.shaderName,m,e.useFog&&e.fog?"#define USE_FOG":"",e.useFog&&e.fogExp2?"#define FOG_EXP2":"",e.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",e.map?"#define USE_MAP":"",e.matcap?"#define USE_MATCAP":"",e.envMap?"#define USE_ENVMAP":"",e.envMap?"#define "+l:"",e.envMap?"#define "+h:"",e.envMap?"#define "+d:"",e.envMapPMREM?"#define ENVMAP_MAX_LOD "+e.envMapMaxLod+".0":"",e.envMapPMREM?"#define ENVMAP_SIZE "+e.envMapSize+".0":"",e.lightMap?"#define USE_LIGHTMAP":"",e.aoMap?"#define USE_AOMAP":"",e.bumpMap?"#define USE_BUMPMAP":"",e.normalMap?"#define USE_NORMALMAP":"",e.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",e.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",e.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",e.emissiveMap?"#define USE_EMISSIVEMAP":"",e.anisotropy?"#define USE_ANISOTROPY":"",e.anisotropyMap?"#define USE_ANISOTROPYMAP":"",e.clearcoat?"#define USE_CLEARCOAT":"",e.clearcoatMap?"#define USE_CLEARCOATMAP":"",e.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",e.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",e.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",e.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",e.dispersion?"#define USE_DISPERSION":"",e.retroreflection?"#define USE_RETROREFLECTION":"",e.iridescence?"#define USE_IRIDESCENCE":"",e.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",e.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",e.specularMap?"#define USE_SPECULARMAP":"",e.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",e.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",e.roughnessMap?"#define USE_ROUGHNESSMAP":"",e.metalnessMap?"#define USE_METALNESSMAP":"",e.alphaMap?"#define USE_ALPHAMAP":"",e.alphaTest?"#define USE_ALPHATEST":"",e.alphaHash?"#define USE_ALPHAHASH":"",e.sheen?"#define USE_SHEEN":"",e.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",e.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",e.transmission?"#define USE_TRANSMISSION":"",e.transmissionMap?"#define USE_TRANSMISSIONMAP":"",e.thicknessMap?"#define USE_THICKNESSMAP":"",e.vertexTangents&&e.flatShading===!1?"#define USE_TANGENT":"",e.vertexColors||e.instancingColor?"#define USE_COLOR":"",e.vertexAlphas||e.batchingColor?"#define USE_COLOR_ALPHA":"",e.vertexUv1s?"#define USE_UV1":"",e.vertexUv2s?"#define USE_UV2":"",e.vertexUv3s?"#define USE_UV3":"",e.pointsUvs?"#define USE_POINTS_UV":"",e.gradientMap?"#define USE_GRADIENTMAP":"",e.flatShading?"#define FLAT_SHADED":"",e.doubleSided?"#define DOUBLE_SIDED":"",e.flipSided?"#define FLIP_SIDED":"",e.shadowMapEnabled?"#define USE_SHADOWMAP":"",e.shadowMapEnabled?"#define "+c:"",e.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",e.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",e.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",e.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",e.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",e.toneMapping!==Jn?"#define TONE_MAPPING":"",e.toneMapping!==Jn?le.tonemapping_pars_fragment:"",e.toneMapping!==Jn?_0("toneMapping",e.toneMapping):"",e.dithering?"#define DITHERING":"",e.opaque?"#define OPAQUE":"",le.colorspace_pars_fragment,m0("linearToOutputTexel",e.outputColorSpace),x0(),e.useDepthPacking?"#define DEPTH_PACKING "+e.depthPacking:"",`
`].filter(fr).join(`
`)),a=Kc(a),a=Zh(a,e),a=Jh(a,e),o=Kc(o),o=Zh(o,e),o=Jh(o,e),a=$h(a),o=$h(o),e.isRawShaderMaterial!==!0&&(f=`#version 300 es
`,x=[u,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+x,p=["#define varying in",e.glslVersion===Bc?"":"layout(location = 0) out highp vec4 pc_fragColor;",e.glslVersion===Bc?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+p);let M=f+x+a,A=f+p+o,y=qh(s,s.VERTEX_SHADER,M),C=qh(s,s.FRAGMENT_SHADER,A);s.attachShader(g,y),s.attachShader(g,C),e.index0AttributeName!==void 0?s.bindAttribLocation(g,0,e.index0AttributeName):e.hasPositionAttribute===!0&&s.bindAttribLocation(g,0,"position"),s.linkProgram(g);function T(B){if(i.debug.checkShaderErrors){let F=s.getProgramInfoLog(g)||"",P=s.getShaderInfoLog(y)||"",S=s.getShaderInfoLog(C)||"",w=F.trim(),R=P.trim(),L=S.trim(),O=!0,k=!0;if(s.getProgramParameter(g,s.LINK_STATUS)===!1)if(O=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(s,g,y,C);else{let N=Yh(s,y,"vertex"),z=Yh(s,C,"fragment");Qt("WebGLProgram: Shader Error "+s.getError()+" - VALIDATE_STATUS "+s.getProgramParameter(g,s.VALIDATE_STATUS)+`

Material Name: `+B.name+`
Material Type: `+B.type+`

Program Info Log: `+w+`
`+N+`
`+z)}else w!==""?ee("WebGLProgram: Program Info Log:",w):(R===""||L==="")&&(k=!1);k&&(B.diagnostics={runnable:O,programLog:w,vertexShader:{log:R,prefix:x},fragmentShader:{log:L,prefix:p}})}s.deleteShader(y),s.deleteShader(C),_=new Ss(s,g),E=y0(s,g)}let _;this.getUniforms=function(){return _===void 0&&T(this),_};let E;this.getAttributes=function(){return E===void 0&&T(this),E};let V=e.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return V===!1&&(V=s.getProgramParameter(g,u0)),V},this.destroy=function(){n.releaseStatesOfProgram(this),s.deleteProgram(g),this.program=void 0},this.type=e.shaderType,this.name=e.shaderName,this.id=f0++,this.cacheKey=t,this.usedTimes=1,this.program=g,this.vertexShader=y,this.fragmentShader=C,this}var D0=0,Qc=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(t,e,n){let s=this._getShaderCacheForMaterial(t);return s.has(e)===!1&&(s.add(e),e.usedTimes++),s.has(n)===!1&&(s.add(n),n.usedTimes++),this}remove(t){let e=this.materialCache.get(t);for(let n of e)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(t),this}getVertexShaderStage(t){return this._getShaderStage(t.vertexShader)}getFragmentShaderStage(t){return this._getShaderStage(t.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(t){let e=this.materialCache,n=e.get(t);return n===void 0&&(n=new Set,e.set(t,n)),n}_getShaderStage(t){let e=this.shaderCache,n=e.get(t);return n===void 0&&(n=new jc(t),e.set(t,n)),n}},jc=class{constructor(t){this.id=D0++,this.code=t,this.usedTimes=0}};function N0(i){return i===Ei||i===cr||i===lr}function U0(i,t,e,n,s,r){let a=new ks,o=new Qc,c=new Set,l=[],h=new Map,d=n.logarithmicDepthBuffer,u={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function m(_){return c.add(_),_===0?"uv":`uv${_}`}function g(_,E,V,B,F,P){let S=B.fog,w=F.geometry,R=_.isMeshStandardMaterial||_.isMeshLambertMaterial||_.isMeshPhongMaterial?B.environment:null,L=_.isMeshStandardMaterial||_.isMeshLambertMaterial&&!_.envMap||_.isMeshPhongMaterial&&!_.envMap,O=t.get(_.envMap||R,L),k=u[_.type],N=n.precision;_.precision!==null&&(N=n.getMaxPrecision(_.precision),N!==_.precision&&ee("WebGLProgram.getParameters:",_.precision,"not supported, using",N,"instead."));let z=w.morphAttributes.position||w.morphAttributes.normal||w.morphAttributes.color,Y=z!==void 0?z.length:0,j=0;w.morphAttributes.position!==void 0&&(j=1),w.morphAttributes.normal!==void 0&&(j=2),w.morphAttributes.color!==void 0&&(j=3);let dt,U,W,q;if(k){let It=Qn[k];dt=It.vertexShader,U=It.fragmentShader}else{dt=_.vertexShader,U=_.fragmentShader;let It=o.getVertexShaderStage(_),ce=o.getFragmentShaderStage(_);o.update(_,It,ce),W=It.id,q=ce.id}let et=i.getRenderTarget(),nt=i.state.buffers.depth.getReversed(),ot=F.isInstancedMesh===!0,ct=F.isBatchedMesh===!0,ht=!!_.map,gt=!!_.matcap,vt=!!O,St=vt&&O.isPMREMTexture===!0,Xt=!!_.aoMap,Tt=!!_.lightMap,Ut=!!_.bumpMap&&_.wireframe===!1,Ht=!!_.normalMap,ue=!!_.displacementMap,Kt=!!_.emissiveMap,be=!!_.metalnessMap,Se=!!_.roughnessMap,Me=_.anisotropy>0,D=_.clearcoat>0,Wt=_.diffuseRoughness>0,Jt=_.dispersion>0,pt=_.retroreflectivity>0,st=_.iridescence>0,kt=_.sheen>0,Rt=_.transmission>0,Ot=Me&&!!_.anisotropyMap,I=D&&!!_.clearcoatMap,v=D&&!!_.clearcoatNormalMap,X=D&&!!_.clearcoatRoughnessMap,ut=Wt&&!!_.diffuseRoughnessMap,at=st&&!!_.iridescenceMap,yt=st&&!!_.iridescenceThicknessMap,mt=kt&&!!_.sheenColorMap,K=kt&&!!_.sheenRoughnessMap,it=!!_.specularMap,Mt=!!_.specularColorMap,bt=!!_.specularIntensityMap,G=Rt&&!!_.transmissionMap,Q=Rt&&!!_.thicknessMap,rt=!!_.gradientMap,_t=!!_.alphaMap,wt=_.alphaTest>0,At=!!_.alphaHash,Yt=!!_.extensions,lt=Jn;_.toneMapped&&(et===null||et.isXRRenderTarget===!0)&&(lt=i.toneMapping);let jt=St?O.isCompressedCubeTexture?O.image[0].mipmaps:O.mipmaps:null,Bt={shaderID:k,shaderType:_.type,shaderName:_.name,vertexShader:dt,fragmentShader:U,defines:_.defines,customVertexShaderID:W,customFragmentShaderID:q,isRawShaderMaterial:_.isRawShaderMaterial===!0,glslVersion:_.glslVersion,precision:N,batching:ct,batchingColor:ct&&F._colorsTexture!==null,instancing:ot,instancingColor:ot&&F.instanceColor!==null,instancingMorph:ot&&F.morphTexture!==null,outputColorSpace:et===null?i.outputColorSpace:et.isXRRenderTarget===!0?et.texture.colorSpace:ve.workingColorSpace,alphaToCoverage:!!_.alphaToCoverage,map:ht,matcap:gt,envMap:vt,envMapMode:vt&&O.mapping,envMapPMREM:St,envMapMaxLod:St?jt.length-1:null,envMapSize:St?jt[0].width:null,aoMap:Xt,lightMap:Tt,bumpMap:Ut,normalMap:Ht,displacementMap:ue,emissiveMap:Kt,normalMapObjectSpace:Ht&&_.normalMapType===vh,normalMapTangentSpace:Ht&&_.normalMapType===_o,packedNormalMap:Ht&&_.normalMapType===_o&&N0(_.normalMap.format),metalnessMap:be,roughnessMap:Se,anisotropy:Me,anisotropyMap:Ot,clearcoat:D,clearcoatMap:I,clearcoatNormalMap:v,clearcoatRoughnessMap:X,diffuseRoughness:Wt,diffuseRoughnessMap:ut,dispersion:Jt,retroreflection:pt,iridescence:st,iridescenceMap:at,iridescenceThicknessMap:yt,sheen:kt,sheenColorMap:mt,sheenRoughnessMap:K,specularMap:it,specularColorMap:Mt,specularIntensityMap:bt,transmission:Rt,transmissionMap:G,thicknessMap:Q,gradientMap:rt,opaque:_.transparent===!1&&_.blending===ys&&_.alphaToCoverage===!1,alphaMap:_t,alphaTest:wt,alphaHash:At,combine:_.combine,mapUv:ht&&m(_.map.channel),aoMapUv:Xt&&m(_.aoMap.channel),lightMapUv:Tt&&m(_.lightMap.channel),bumpMapUv:Ut&&m(_.bumpMap.channel),normalMapUv:Ht&&m(_.normalMap.channel),displacementMapUv:ue&&m(_.displacementMap.channel),emissiveMapUv:Kt&&m(_.emissiveMap.channel),metalnessMapUv:be&&m(_.metalnessMap.channel),roughnessMapUv:Se&&m(_.roughnessMap.channel),anisotropyMapUv:Ot&&m(_.anisotropyMap.channel),clearcoatMapUv:I&&m(_.clearcoatMap.channel),clearcoatNormalMapUv:v&&m(_.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:X&&m(_.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ut&&m(_.diffuseRoughnessMap.channel),iridescenceMapUv:at&&m(_.iridescenceMap.channel),iridescenceThicknessMapUv:yt&&m(_.iridescenceThicknessMap.channel),sheenColorMapUv:mt&&m(_.sheenColorMap.channel),sheenRoughnessMapUv:K&&m(_.sheenRoughnessMap.channel),specularMapUv:it&&m(_.specularMap.channel),specularColorMapUv:Mt&&m(_.specularColorMap.channel),specularIntensityMapUv:bt&&m(_.specularIntensityMap.channel),transmissionMapUv:G&&m(_.transmissionMap.channel),thicknessMapUv:Q&&m(_.thicknessMap.channel),alphaMapUv:_t&&m(_.alphaMap.channel),vertexTangents:!!w.attributes.tangent&&(Ht||Me),vertexNormals:!!w.attributes.normal,vertexColors:_.vertexColors,vertexAlphas:_.vertexColors===!0&&!!w.attributes.color&&w.attributes.color.itemSize===4,pointsUvs:F.isPoints===!0&&!!w.attributes.uv&&(ht||_t),fog:!!S,useFog:_.fog===!0,fogExp2:!!S&&S.isFogExp2,flatShading:_.wireframe===!1&&(_.flatShading===!0||w.attributes.normal===void 0&&Ht===!1&&(_.isMeshLambertMaterial||_.isMeshPhongMaterial||_.isMeshStandardMaterial||_.isMeshPhysicalMaterial)),sizeAttenuation:_.sizeAttenuation===!0,logarithmicDepthBuffer:d,reversedDepthBuffer:nt,skinning:F.isSkinnedMesh===!0,hasPositionAttribute:w.attributes.position!==void 0,morphTargets:w.morphAttributes.position!==void 0,morphNormals:w.morphAttributes.normal!==void 0,morphColors:w.morphAttributes.color!==void 0,morphTargetsCount:Y,morphTextureStride:j,numSunLights:E.sun.length,numDirLights:E.directional.length,numPointLights:E.point.length,numSpotLights:E.spot.length,numSpotLightMaps:E.spotLightMap.length,numRectAreaLights:E.rectArea.length,numHemiLights:E.hemi.length,numSunLightShadows:E.sunShadowMap.length,numDirLightShadows:E.directionalShadowMap.length,numPointLightShadows:E.pointShadowMap.length,numSpotLightShadows:E.spotShadowMap.length,numSpotLightShadowsWithMaps:E.numSpotLightShadowsWithMaps,numLightProbeGrids:P.filter(It=>It.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:_.dithering,shadowMapEnabled:i.shadowMap.enabled&&V.length>0,shadowMapType:i.shadowMap.type,toneMapping:lt,decodeVideoTexture:ht&&_.map.isVideoTexture===!0&&ve.getTransfer(_.map.colorSpace)===we,decodeVideoTextureEmissive:Kt&&_.emissiveMap.isVideoTexture===!0&&ve.getTransfer(_.emissiveMap.colorSpace)===we,premultipliedAlpha:_.premultipliedAlpha,doubleSided:_.side===hn,flipSided:_.side===Je,useDepthPacking:_.depthPacking>=0,depthPacking:_.depthPacking||0,index0AttributeName:_.index0AttributeName,extensionClipCullDistance:Yt&&_.extensions.clipCullDistance===!0&&e.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Yt&&_.extensions.multiDraw===!0||ct)&&e.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:e.has("KHR_parallel_shader_compile"),customProgramCacheKey:_.customProgramCacheKey()};return Bt.vertexUv1s=c.has(1),Bt.vertexUv2s=c.has(2),Bt.vertexUv3s=c.has(3),c.clear(),Bt}function x(_){let E=[];if(_.shaderID?E.push(_.shaderID):(E.push(_.customVertexShaderID),E.push(_.customFragmentShaderID)),_.defines!==void 0)for(let V in _.defines)E.push(V),E.push(_.defines[V]);return _.isRawShaderMaterial===!1&&(p(E,_),f(E,_)),E.push(_.customProgramCacheKey),E.join()}function p(_,E){_.push(E.precision),_.push(E.outputColorSpace),_.push(E.envMapMode),_.push(E.envMapPMREM),_.push(E.envMapMaxLod),_.push(E.envMapSize),_.push(E.mapUv),_.push(E.alphaMapUv),_.push(E.lightMapUv),_.push(E.aoMapUv),_.push(E.bumpMapUv),_.push(E.normalMapUv),_.push(E.displacementMapUv),_.push(E.emissiveMapUv),_.push(E.metalnessMapUv),_.push(E.roughnessMapUv),_.push(E.anisotropyMapUv),_.push(E.clearcoatMapUv),_.push(E.clearcoatNormalMapUv),_.push(E.clearcoatRoughnessMapUv),_.push(E.diffuseRoughnessMapUv),_.push(E.iridescenceMapUv),_.push(E.iridescenceThicknessMapUv),_.push(E.sheenColorMapUv),_.push(E.sheenRoughnessMapUv),_.push(E.specularMapUv),_.push(E.specularColorMapUv),_.push(E.specularIntensityMapUv),_.push(E.transmissionMapUv),_.push(E.thicknessMapUv),_.push(E.combine),_.push(E.fogExp2),_.push(E.sizeAttenuation),_.push(E.morphTargetsCount),_.push(E.numSunLights),_.push(E.numDirLights),_.push(E.numPointLights),_.push(E.numSpotLights),_.push(E.numSpotLightMaps),_.push(E.numHemiLights),_.push(E.numRectAreaLights),_.push(E.numSunLightShadows),_.push(E.numDirLightShadows),_.push(E.numPointLightShadows),_.push(E.numSpotLightShadows),_.push(E.numSpotLightShadowsWithMaps),_.push(E.numLightProbeGrids),_.push(E.shadowMapType),_.push(E.toneMapping),_.push(E.numClippingPlanes),_.push(E.numClipIntersection),_.push(E.depthPacking)}function f(_,E){a.disableAll(),E.instancing&&a.enable(0),E.instancingColor&&a.enable(1),E.instancingMorph&&a.enable(2),E.matcap&&a.enable(3),E.envMap&&a.enable(4),E.normalMapObjectSpace&&a.enable(5),E.normalMapTangentSpace&&a.enable(6),E.clearcoat&&a.enable(7),E.iridescence&&a.enable(8),E.alphaTest&&a.enable(9),E.vertexColors&&a.enable(10),E.vertexAlphas&&a.enable(11),E.vertexUv1s&&a.enable(12),E.vertexUv2s&&a.enable(13),E.vertexUv3s&&a.enable(14),E.vertexTangents&&a.enable(15),E.anisotropy&&a.enable(16),E.alphaHash&&a.enable(17),E.batching&&a.enable(18),E.dispersion&&a.enable(19),E.retroreflection&&a.enable(24),E.diffuseRoughness&&a.enable(25),E.batchingColor&&a.enable(20),E.gradientMap&&a.enable(21),E.packedNormalMap&&a.enable(22),E.vertexNormals&&a.enable(23),_.push(a.mask),a.disableAll(),E.fog&&a.enable(0),E.useFog&&a.enable(1),E.flatShading&&a.enable(2),E.logarithmicDepthBuffer&&a.enable(3),E.reversedDepthBuffer&&a.enable(4),E.skinning&&a.enable(5),E.morphTargets&&a.enable(6),E.morphNormals&&a.enable(7),E.morphColors&&a.enable(8),E.premultipliedAlpha&&a.enable(9),E.shadowMapEnabled&&a.enable(10),E.doubleSided&&a.enable(11),E.flipSided&&a.enable(12),E.useDepthPacking&&a.enable(13),E.dithering&&a.enable(14),E.transmission&&a.enable(15),E.sheen&&a.enable(16),E.opaque&&a.enable(17),E.pointsUvs&&a.enable(18),E.decodeVideoTexture&&a.enable(19),E.decodeVideoTextureEmissive&&a.enable(20),E.alphaToCoverage&&a.enable(21),E.numLightProbeGrids>0&&a.enable(22),E.hasPositionAttribute&&a.enable(23),_.push(a.mask)}function M(_){let E=u[_.type],V;if(E){let B=Qn[E];V=Lh.clone(B.uniforms)}else V=_.uniforms;return V}function A(_,E){let V=h.get(E);return V!==void 0?++V.usedTimes:(V=new L0(i,E,_,s),l.push(V),h.set(E,V)),V}function y(_){if(--_.usedTimes===0){let E=l.indexOf(_);l[E]=l[l.length-1],l.pop(),h.delete(_.cacheKey),_.destroy()}}function C(_){o.remove(_)}function T(){o.dispose()}return{getParameters:g,getProgramCacheKey:x,getUniforms:M,acquireProgram:A,releaseProgram:y,releaseShaderCache:C,programs:l,dispose:T}}function F0(){let i=new WeakMap;function t(a){return i.has(a)}function e(a){let o=i.get(a);return o===void 0&&(o={},i.set(a,o)),o}function n(a){i.delete(a)}function s(a,o,c){i.get(a)[o]=c}function r(){i=new WeakMap}return{has:t,get:e,remove:n,update:s,dispose:r}}function O0(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.material.id!==t.material.id?i.material.id-t.material.id:i.materialVariant!==t.materialVariant?i.materialVariant-t.materialVariant:i.z!==t.z?i.z-t.z:i.id-t.id}function Qh(i,t){return i.groupOrder!==t.groupOrder?i.groupOrder-t.groupOrder:i.renderOrder!==t.renderOrder?i.renderOrder-t.renderOrder:i.z!==t.z?t.z-i.z:i.id-t.id}function jh(){let i=[],t=0,e=[],n=[],s=[];function r(){t=0,e.length=0,n.length=0,s.length=0}function a(u){let m=0;return u.isInstancedMesh&&(m+=2),u.isSkinnedMesh&&(m+=1),m}function o(u,m,g,x,p,f){let M=i[t];return M===void 0?(M={id:u.id,object:u,geometry:m,material:g,materialVariant:a(u),groupOrder:x,renderOrder:u.renderOrder,z:p,group:f},i[t]=M):(M.id=u.id,M.object=u,M.geometry=m,M.material=g,M.materialVariant=a(u),M.groupOrder=x,M.renderOrder=u.renderOrder,M.z=p,M.group=f),t++,M}function c(u,m,g,x,p,f,M){M.reversedDepth===!0&&(p=-p);let A=o(u,m,g,x,p,f);g.transmission>0?n.push(A):g.transparent===!0?s.push(A):e.push(A)}function l(u,m,g,x,p,f){let M=o(u,m,g,x,p,f);g.transmission>0?n.unshift(M):g.transparent===!0?s.unshift(M):e.unshift(M)}function h(u,m){e.length>1&&e.sort(u||O0),n.length>1&&n.sort(m||Qh),s.length>1&&s.sort(m||Qh)}function d(){for(let u=t,m=i.length;u<m;u++){let g=i[u];if(g.id===null)break;g.id=null,g.object=null,g.geometry=null,g.material=null,g.group=null}}return{opaque:e,transmissive:n,transparent:s,init:r,push:c,unshift:l,finish:d,sort:h}}function B0(){let i=new WeakMap;function t(n,s){let r=i.get(n),a;return r===void 0?(a=new jh,i.set(n,[a])):s>=r.length?(a=new jh,r.push(a)):a=r[s],a}function e(){i=new WeakMap}return{get:t,dispose:e}}function z0(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"SunLight":case"DirectionalLight":e={direction:new J,color:new se};break;case"SpotLight":e={position:new J,direction:new J,color:new se,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":e={position:new J,color:new se,distance:0,decay:0};break;case"HemisphereLight":e={direction:new J,skyColor:new se,groundColor:new se};break;case"RectAreaLight":e={color:new se,position:new J,halfWidth:new J,halfHeight:new J};break}return i[t.id]=e,e}}}function G0(){let i={};return{get:function(t){if(i[t.id]!==void 0)return i[t.id];let e;switch(t.type){case"SunLight":case"DirectionalLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new fe};break;case"SpotLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new fe};break;case"PointLight":e={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new fe,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[t.id]=e,e}}}var k0=0;function V0(i,t){return(t.castShadow?2:0)-(i.castShadow?2:0)+(t.map?1:0)-(i.map?1:0)}function H0(i){let t=new z0,e=G0(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},s=new J,r=new Ce,a=new Ce;function o(l){let h=0,d=0,u=0,m=0,g=0,x=0,p=0,f=0,M=0,A=0,y=0,C=0,T=0,_=0,E=0,V=0;l.sort(V0);for(let F=0,P=l.length;F<P;F++){let S=l[F],w=S.color,R=S.intensity,L=S.distance,O=null;if(S.shadow&&S.shadow.map&&(S.shadow.map.texture.format===Ei?O=S.shadow.map.texture:O=S.shadow.map.depthTexture||S.shadow.map.texture),S.isAmbientLight)h+=w.r*R,d+=w.g*R,u+=w.b*R;else if(S.isSunLight){let k=t.get(S);if(k.color.copy(S.color).multiplyScalar(S.intensity),S.castShadow){let N=S.shadow,z=e.get(S);z.shadowIntensity=N.intensity,z.shadowBias=N.bias,z.shadowNormalBias=N.normalBias,z.shadowRadius=N.radius,z.shadowMapSize.copy(N.mapSize).multiply(N.getFrameExtents()),n.sunShadow[g]=z,n.sunShadowMap[g]=O;let Y=N.getViewportCount();for(let j=0;j<Y;j++)n.sunShadowMatrix[x+j]=N.getMatrix(j),n.sunShadowCascade[x+j]=N._cascadeData[j];x+=Y,g++}n.sun[m]=k,m++}else if(S.isDirectionalLight){let k=t.get(S);if(k.color.copy(S.color).multiplyScalar(S.intensity),S.castShadow){let N=S.shadow,z=e.get(S);z.shadowIntensity=N.intensity,z.shadowBias=N.bias,z.shadowNormalBias=N.normalBias,z.shadowRadius=N.radius,z.shadowMapSize=N.mapSize,n.directionalShadow[p]=z,n.directionalShadowMap[p]=O,n.directionalShadowMatrix[p]=S.shadow.matrix,C++}n.directional[p]=k,p++}else if(S.isSpotLight){let k=t.get(S);k.position.setFromMatrixPosition(S.matrixWorld),k.color.copy(w).multiplyScalar(R),k.distance=L,k.coneCos=Math.cos(S.angle),k.penumbraCos=Math.cos(S.angle*(1-S.penumbra)),k.decay=S.decay,n.spot[M]=k;let N=S.shadow;if(S.map&&(n.spotLightMap[E]=S.map,E++,N.updateMatrices(S),S.castShadow&&V++),n.spotLightMatrix[M]=N.matrix,S.castShadow){let z=e.get(S);z.shadowIntensity=N.intensity,z.shadowBias=N.bias,z.shadowNormalBias=N.normalBias,z.shadowRadius=N.radius,z.shadowMapSize=N.mapSize,n.spotShadow[M]=z,n.spotShadowMap[M]=O,_++}M++}else if(S.isRectAreaLight){let k=t.get(S);k.color.copy(w).multiplyScalar(R),k.halfWidth.set(S.width*.5,0,0),k.halfHeight.set(0,S.height*.5,0),n.rectArea[A]=k,A++}else if(S.isPointLight){let k=t.get(S);if(k.color.copy(S.color).multiplyScalar(S.intensity),k.distance=S.distance,k.decay=S.decay,S.castShadow){let N=S.shadow,z=e.get(S);z.shadowIntensity=N.intensity,z.shadowBias=N.bias,z.shadowNormalBias=N.normalBias,z.shadowRadius=N.radius,z.shadowMapSize=N.mapSize,z.shadowCameraNear=N.camera.near,z.shadowCameraFar=N.camera.far,n.pointShadow[f]=z,n.pointShadowMap[f]=O,n.pointShadowMatrix[f]=S.shadow.matrix,T++}n.point[f]=k,f++}else if(S.isHemisphereLight){let k=t.get(S);k.skyColor.copy(S.color).multiplyScalar(R),k.groundColor.copy(S.groundColor).multiplyScalar(R),n.hemi[y]=k,y++}}A>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=Pt.LTC_FLOAT_1,n.rectAreaLTC2=Pt.LTC_FLOAT_2):(n.rectAreaLTC1=Pt.LTC_HALF_1,n.rectAreaLTC2=Pt.LTC_HALF_2)),n.ambient[0]=h,n.ambient[1]=d,n.ambient[2]=u;let B=n.hash;(B.sunLength!==m||B.directionalLength!==p||B.pointLength!==f||B.spotLength!==M||B.rectAreaLength!==A||B.hemiLength!==y||B.numSunShadows!==g||B.numDirectionalShadows!==C||B.numPointShadows!==T||B.numSpotShadows!==_||B.numSpotMaps!==E)&&(n.sun.length=m,n.directional.length=p,n.spot.length=M,n.rectArea.length=A,n.point.length=f,n.hemi.length=y,n.sunShadow.length=g,n.sunShadowMap.length=g,n.sunShadowMatrix.length=x,n.sunShadowCascade.length=x,n.directionalShadow.length=C,n.directionalShadowMap.length=C,n.directionalShadowMatrix.length=C,n.pointShadow.length=T,n.pointShadowMap.length=T,n.pointShadowMatrix.length=T,n.spotShadow.length=_,n.spotShadowMap.length=_,n.spotLightMatrix.length=_+E-V,n.spotLightMap.length=E,n.numSpotLightShadowsWithMaps=V,B.sunLength=m,B.directionalLength=p,B.pointLength=f,B.spotLength=M,B.rectAreaLength=A,B.hemiLength=y,B.numSunShadows=g,B.numDirectionalShadows=C,B.numPointShadows=T,B.numSpotShadows=_,B.numSpotMaps=E,n.version=k0++)}function c(l,h){let d=0,u=0,m=0,g=0,x=0,p=0,f=h.matrixWorldInverse;for(let M=0,A=l.length;M<A;M++){let y=l[M];if(y.isSunLight){let C=n.sun[d];C.direction.setFromMatrixPosition(y.matrixWorld),C.direction.transformDirection(f),d++}else if(y.isDirectionalLight){let C=n.directional[u];C.direction.setFromMatrixPosition(y.matrixWorld),s.setFromMatrixPosition(y.target.matrixWorld),C.direction.sub(s),C.direction.transformDirection(f),u++}else if(y.isSpotLight){let C=n.spot[g];C.position.setFromMatrixPosition(y.matrixWorld),C.position.applyMatrix4(f),C.direction.setFromMatrixPosition(y.matrixWorld),s.setFromMatrixPosition(y.target.matrixWorld),C.direction.sub(s),C.direction.transformDirection(f),g++}else if(y.isRectAreaLight){let C=n.rectArea[x];C.position.setFromMatrixPosition(y.matrixWorld),C.position.applyMatrix4(f),a.identity(),r.copy(y.matrixWorld),r.premultiply(f),a.extractRotation(r),C.halfWidth.set(y.width*.5,0,0),C.halfHeight.set(0,y.height*.5,0),C.halfWidth.applyMatrix4(a),C.halfHeight.applyMatrix4(a),x++}else if(y.isPointLight){let C=n.point[m];C.position.setFromMatrixPosition(y.matrixWorld),C.position.applyMatrix4(f),m++}else if(y.isHemisphereLight){let C=n.hemi[p];C.direction.setFromMatrixPosition(y.matrixWorld),C.direction.transformDirection(f),p++}}}return{setup:o,setupView:c,state:n}}function tu(i){let t=new H0(i),e=[],n=[],s=[];function r(d){h.camera=d,e.length=0,n.length=0,s.length=0}function a(d){d.isLightProbeGrid?s.push(d):e.push(d)}function o(d){n.push(d)}function c(){t.setup(e),s.sort((d,u)=>d.priority-u.priority||d.id-u.id)}function l(d){t.setupView(e,d)}let h={lightsArray:e,shadowsArray:n,lightProbeGridArray:s,camera:null,lights:t,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:h,setupLights:c,setupLightsView:l,pushLight:a,pushShadow:o}}function W0(i){let t=new WeakMap;function e(s,r=0){let a=t.get(s),o;return a===void 0?(o=new tu(i),t.set(s,[o])):r>=a.length?(o=new tu(i),a.push(o)):o=a[r],o}function n(){t=new WeakMap}return{get:e,dispose:n}}var q0=`void main() {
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
}`,Y0=[new J(1,0,0),new J(-1,0,0),new J(0,1,0),new J(0,-1,0),new J(0,0,1),new J(0,0,-1)],Z0=[new J(0,-1,0),new J(0,-1,0),new J(0,0,1),new J(0,0,-1),new J(0,-1,0),new J(0,-1,0)],eu=new Ce,ur=new J,Xc=new J;function J0(i,t,e){let n=new bi,s=new fe,r=new fe,a=new Re,o=new va,c=new Ma,l={},h=e.maxTextureSize,d={[On]:Je,[Je]:On,[hn]:hn},u=new Zn({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new fe},radius:{value:4}},vertexShader:q0,fragmentShader:X0}),m=u.clone();m.defines.HORIZONTAL_PASS=1;let g=new wn;g.setAttribute("position",new Ye(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let x=new ne(g,u),p=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=Gi;let f=this.type;this.render=function(T,_,E){if(p.enabled===!1||p.autoUpdate===!1&&p.needsUpdate===!1||T.length===0)return;this.type===$l&&(ee("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=Gi);let V=i.getRenderTarget(),B=i.getActiveCubeFace(),F=i.getActiveMipmapLevel(),P=i.state;P.setBlending(ki),P.buffers.depth.getReversed()===!0?P.buffers.color.setClear(0,0,0,0):P.buffers.color.setClear(1,1,1,1),P.buffers.depth.setTest(!0),P.setScissorTest(!1);let S=f!==this.type;S&&_.traverse(function(w){w.material&&(Array.isArray(w.material)?w.material.forEach(R=>R.needsUpdate=!0):w.material.needsUpdate=!0)});for(let w=0,R=T.length;w<R;w++){let L=T[w],O=L.shadow;if(O===void 0){ee("WebGLShadowMap:",L,"has no shadow.");continue}if(O.autoUpdate===!1&&O.needsUpdate===!1)continue;s.copy(O.mapSize);let k=O.getFrameExtents();s.multiply(k),r.copy(O.mapSize),(s.x>h||s.y>h)&&(s.x>h&&(r.x=Math.floor(h/k.x),s.x=r.x*k.x,O.mapSize.x=r.x),s.y>h&&(r.y=Math.floor(h/k.y),s.y=r.y*k.y,O.mapSize.y=r.y));let N=i.state.buffers.depth.getReversed();if(O.camera._reversedDepth=N,O.map===null||S===!0){if(O.map!==null&&(O.map.depthTexture!==null&&(O.map.depthTexture.dispose(),O.map.depthTexture=null),O.map.dispose()),this.type===Ms){if(L.isPointLight){ee("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}O.map=new _n(s.x,s.y,{format:Ei,type:zn,minFilter:Ve,magFilter:Ve,generateMipmaps:!1}),O.map.texture.name=L.name+".shadowMap",O.map.depthTexture=new ai(s.x,s.y,An),O.map.depthTexture.name=L.name+".shadowMapDepth",O.map.depthTexture.format=Xn,O.map.depthTexture.compareFunction=null,O.map.depthTexture.minFilter=Ne,O.map.depthTexture.magFilter=Ne}else L.isPointLight?(O.map=new dr(s.x),O.map.depthTexture=new Ys(s.x,Bn)):(O.map=new _n(s.x,s.y),O.map.depthTexture=new ai(s.x,s.y,Bn)),O.map.depthTexture.name=L.name+".shadowMap",O.map.depthTexture.format=Xn,this.type===Gi?(O.map.depthTexture.compareFunction=N?Fc:Uc,O.map.depthTexture.minFilter=Ve,O.map.depthTexture.magFilter=Ve):(O.map.depthTexture.compareFunction=null,O.map.depthTexture.minFilter=Ne,O.map.depthTexture.magFilter=Ne);O.camera.updateProjectionMatrix()}O.map.isWebGLCubeRenderTarget!==!0&&(O.map.width!==s.x||O.map.height!==s.y)&&O.map.setSize(s.x,s.y);let z=O.map.isWebGLCubeRenderTarget?6:O.getViewportCount();L.isPointLight!==!0&&O.updateMatrices(L,E);let Y=(O.camera.layers.mask&4294967294)!==0?O.camera.layers:E.layers;for(let j=0;j<z;j++){let dt=O.getCamera(j);if(L.isPointLight){let U=O.camera,W=O.matrix,q=L.distance||U.far;q!==U.far&&(U.far=q,U.updateProjectionMatrix()),ur.setFromMatrixPosition(L.matrixWorld),U.position.copy(ur),Xc.copy(U.position),Xc.add(Y0[j]),U.up.copy(Z0[j]),U.lookAt(Xc),U.updateMatrixWorld(),W.makeTranslation(-ur.x,-ur.y,-ur.z),eu.multiplyMatrices(U.projectionMatrix,U.matrixWorldInverse),O._frustum.setFromProjectionMatrix(eu,U.coordinateSystem,U.reversedDepth)}if(O.map.isWebGLCubeRenderTarget)i.setRenderTarget(O.map,j),i.clear();else{j===0&&(i.setRenderTarget(O.map),i.clear());let U=O.getViewport(j);a.set(r.x*U.x,r.y*U.y,r.x*U.z,r.y*U.w),P.viewport(a)}n=O.getFrustum(j),y(_,E,dt,L,Y,this.type)}O.isPointLightShadow!==!0&&this.type===Ms&&M(O,E),O.needsUpdate=!1}f=this.type,p.needsUpdate=!1,i.setRenderTarget(V,B,F)};function M(T,_){let E=t.update(x);u.defines.VSM_SAMPLES!==T.blurSamples&&(u.defines.VSM_SAMPLES=T.blurSamples,m.defines.VSM_SAMPLES=T.blurSamples,u.needsUpdate=!0,m.needsUpdate=!0),T.mapPass===null?T.mapPass=new _n(s.x,s.y,{format:Ei,type:zn}):(T.mapPass.width!==T.map.width||T.mapPass.height!==T.map.height)&&T.mapPass.setSize(T.map.width,T.map.height),u.uniforms.shadow_pass.value=T.map.depthTexture,u.uniforms.resolution.value.set(T.map.width,T.map.height),u.uniforms.radius.value=T.radius,i.setRenderTarget(T.mapPass),i.clear(),i.renderBufferDirect(_,null,E,u,x,null),m.uniforms.shadow_pass.value=T.mapPass.texture,m.uniforms.resolution.value.set(T.map.width,T.map.height),m.uniforms.radius.value=T.radius,i.setRenderTarget(T.map),i.clear(),i.renderBufferDirect(_,null,E,m,x,null)}function A(T,_,E,V){let B=null,F=E.isPointLight===!0?T.customDistanceMaterial:T.customDepthMaterial;if(F!==void 0)B=F;else if(B=E.isPointLight===!0?c:o,i.localClippingEnabled&&_.clipShadows===!0&&Array.isArray(_.clippingPlanes)&&_.clippingPlanes.length!==0||_.displacementMap&&_.displacementScale!==0||_.alphaMap&&_.alphaTest>0||_.map&&_.alphaTest>0||_.alphaToCoverage===!0){let P=B.uuid,S=_.uuid,w=l[P];w===void 0&&(w={},l[P]=w);let R=w[S];R===void 0&&(R=B.clone(),w[S]=R,_.addEventListener("dispose",C)),B=R}if(B.visible=_.visible,B.wireframe=_.wireframe,V===Ms?B.side=_.shadowSide!==null?_.shadowSide:_.side:B.side=_.shadowSide!==null?_.shadowSide:d[_.side],B.alphaMap=_.alphaMap,B.alphaTest=_.alphaToCoverage===!0?.5:_.alphaTest,B.map=_.map,B.clipShadows=_.clipShadows,B.clippingPlanes=_.clippingPlanes,B.clipIntersection=_.clipIntersection,B.displacementMap=_.displacementMap,B.displacementScale=_.displacementScale,B.displacementBias=_.displacementBias,B.wireframeLinewidth=_.wireframeLinewidth,B.linewidth=_.linewidth,E.isPointLight===!0&&B.isMeshDistanceMaterial===!0){let P=i.properties.get(B);P.light=E}return B}function y(T,_,E,V,B,F){if(T.visible===!1)return;if(T.layers.test(B)&&(T.isMesh||T.isLine||T.isPoints)&&(T.castShadow||T.receiveShadow&&F===Ms)&&(!T.frustumCulled||T.intersectsFrustum(n))){T.modelViewMatrix.multiplyMatrices(E.matrixWorldInverse,T.matrixWorld);let w=t.update(T),R=T.material;if(Array.isArray(R)){let L=w.groups;for(let O=0,k=L.length;O<k;O++){let N=L[O],z=R[N.materialIndex];if(z&&z.visible){let Y=A(T,z,V,F);T.onBeforeShadow(i,T,_,E,w,Y,N),i.renderBufferDirect(E,null,w,Y,T,N),T.onAfterShadow(i,T,_,E,w,Y,N)}}}else if(R.visible){let L=A(T,R,V,F);T.onBeforeShadow(i,T,_,E,w,L,null),i.renderBufferDirect(E,null,w,L,T,null),T.onAfterShadow(i,T,_,E,w,L,null)}}let S=T.children;for(let w=0,R=S.length;w<R;w++)y(S[w],_,E,V,B,F)}function C(T){T.target.removeEventListener("dispose",C);for(let E in l){let V=l[E],B=T.target.uuid;B in V&&(V[B].dispose(),delete V[B])}}}function $0(i,t){function e(){let G=!1,Q=new Re,rt=null,_t=new Re(0,0,0,0);return{setMask:function(wt){rt!==wt&&!G&&(i.colorMask(wt,wt,wt,wt),rt=wt)},setLocked:function(wt){G=wt},setClear:function(wt,At,Yt,lt,jt){jt===!0&&(wt*=lt,At*=lt,Yt*=lt),Q.set(wt,At,Yt,lt),_t.equals(Q)===!1&&(i.clearColor(wt,At,Yt,lt),_t.copy(Q))},reset:function(){G=!1,rt=null,_t.set(-1,0,0,0)}}}function n(){let G=!1,Q=!1,rt=null,_t=null,wt=null;return{setReversed:function(At){if(Q!==At){let Yt=t.get("EXT_clip_control");At?Yt.clipControlEXT(Yt.LOWER_LEFT_EXT,Yt.ZERO_TO_ONE_EXT):Yt.clipControlEXT(Yt.LOWER_LEFT_EXT,Yt.NEGATIVE_ONE_TO_ONE_EXT),Q=At;let lt=wt;wt=null,this.setClear(lt)}},getReversed:function(){return Q},setTest:function(At){At?nt(i.DEPTH_TEST):ot(i.DEPTH_TEST)},setMask:function(At){rt!==At&&!G&&(i.depthMask(At),rt=At)},setFunc:function(At){if(Q&&(At=Ih[At]),_t!==At){switch(At){case na:i.depthFunc(i.NEVER);break;case ia:i.depthFunc(i.ALWAYS);break;case sa:i.depthFunc(i.LESS);break;case us:i.depthFunc(i.LEQUAL);break;case ra:i.depthFunc(i.EQUAL);break;case aa:i.depthFunc(i.GEQUAL);break;case oa:i.depthFunc(i.GREATER);break;case ca:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}_t=At}},setLocked:function(At){G=At},setClear:function(At){wt!==At&&(wt=At,Q&&(At=1-At),i.clearDepth(At))},reset:function(){G=!1,rt=null,_t=null,wt=null,Q=!1}}}function s(){let G=!1,Q=null,rt=null,_t=null,wt=null,At=null,Yt=null,lt=null,jt=null;return{setTest:function(Bt){G||(Bt?nt(i.STENCIL_TEST):ot(i.STENCIL_TEST))},setMask:function(Bt){Q!==Bt&&!G&&(i.stencilMask(Bt),Q=Bt)},setFunc:function(Bt,It,ce){(rt!==Bt||_t!==It||wt!==ce)&&(i.stencilFunc(Bt,It,ce),rt=Bt,_t=It,wt=ce)},setOp:function(Bt,It,ce){(At!==Bt||Yt!==It||lt!==ce)&&(i.stencilOp(Bt,It,ce),At=Bt,Yt=It,lt=ce)},setLocked:function(Bt){G=Bt},setClear:function(Bt){jt!==Bt&&(i.clearStencil(Bt),jt=Bt)},reset:function(){G=!1,Q=null,rt=null,_t=null,wt=null,At=null,Yt=null,lt=null,jt=null}}}let r=new e,a=new n,o=new s,c={},l=new WeakMap,h={},d={},u={},m=new WeakMap,g=[],x=null,p=!1,f=null,M=null,A=null,y=null,C=null,T=null,_=null,E=new se(0,0,0),V=0,B=!1,F=null,P=null,S=null,w=null,R=null,L=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),O=!1,k=0,N=i.getParameter(i.VERSION);N.indexOf("WebGL")!==-1?(k=parseFloat(/^WebGL (\d)/.exec(N)[1]),O=k>=1):N.indexOf("OpenGL ES")!==-1&&(k=parseFloat(/^OpenGL ES (\d)/.exec(N)[1]),O=k>=2);let z=null,Y={},j=i.getParameter(i.SCISSOR_BOX),dt=i.getParameter(i.VIEWPORT),U=new Re().fromArray(j),W=new Re().fromArray(dt);function q(G,Q,rt,_t){let wt=new Uint8Array(4),At=i.createTexture();i.bindTexture(G,At),i.texParameteri(G,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(G,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Yt=0;Yt<rt;Yt++)G===i.TEXTURE_3D||G===i.TEXTURE_2D_ARRAY?i.texImage3D(Q,0,i.RGBA,1,1,_t,0,i.RGBA,i.UNSIGNED_BYTE,wt):i.texImage2D(Q+Yt,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,wt);return At}let et={};et[i.TEXTURE_2D]=q(i.TEXTURE_2D,i.TEXTURE_2D,1),et[i.TEXTURE_CUBE_MAP]=q(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),et[i.TEXTURE_2D_ARRAY]=q(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),et[i.TEXTURE_3D]=q(i.TEXTURE_3D,i.TEXTURE_3D,1,1),r.setClear(0,0,0,1),a.setClear(1),o.setClear(0),nt(i.DEPTH_TEST),a.setFunc(us),Ht(!1),ue(dc),nt(i.CULL_FACE),Tt(ki);function nt(G){h[G]!==!0&&(i.enable(G),h[G]=!0)}function ot(G){h[G]!==!1&&(i.disable(G),h[G]=!1)}function ct(G,Q){return G===i.FRAMEBUFFER?u[i.DRAW_FRAMEBUFFER]===Q&&u[i.READ_FRAMEBUFFER]===Q?!1:(i.bindFramebuffer(i.FRAMEBUFFER,Q),u[i.DRAW_FRAMEBUFFER]=Q,u[i.READ_FRAMEBUFFER]=Q,!0):u[G]===Q?!1:(i.bindFramebuffer(G,Q),u[G]=Q,!0)}function ht(G){return G===i.FRAMEBUFFER&&(G=i.DRAW_FRAMEBUFFER),u[G]||null}function gt(G,Q){let rt=g,_t=!1;if(G){rt=m.get(Q),rt===void 0&&(rt=[],m.set(Q,rt));let wt=G.textures;if(rt.length!==wt.length||rt[0]!==i.COLOR_ATTACHMENT0){for(let At=0,Yt=wt.length;At<Yt;At++)rt[At]=i.COLOR_ATTACHMENT0+At;rt.length=wt.length,_t=!0}}else rt[0]!==i.BACK&&(rt[0]=i.BACK,_t=!0);_t&&i.drawBuffers(rt)}function vt(G){return x!==G?(i.useProgram(G),x=G,!0):!1}let St={[Vi]:i.FUNC_ADD,[Ql]:i.FUNC_SUBTRACT,[jl]:i.FUNC_REVERSE_SUBTRACT};St[th]=i.MIN,St[eh]=i.MAX;let Xt={[nh]:i.ZERO,[ih]:i.ONE,[sh]:i.SRC_COLOR,[_c]:i.SRC_ALPHA,[hh]:i.SRC_ALPHA_SATURATE,[ch]:i.DST_COLOR,[ah]:i.DST_ALPHA,[rh]:i.ONE_MINUS_SRC_COLOR,[xc]:i.ONE_MINUS_SRC_ALPHA,[lh]:i.ONE_MINUS_DST_COLOR,[oh]:i.ONE_MINUS_DST_ALPHA,[uh]:i.CONSTANT_COLOR,[fh]:i.ONE_MINUS_CONSTANT_COLOR,[dh]:i.CONSTANT_ALPHA,[ph]:i.ONE_MINUS_CONSTANT_ALPHA};function Tt(G,Q,rt,_t,wt,At,Yt,lt,jt,Bt){if(G===ki){p===!0&&(ot(i.BLEND),p=!1);return}if(p===!1&&(nt(i.BLEND),p=!0),G!==Kl){if(G!==f||Bt!==B){if((M!==Vi||C!==Vi)&&(i.blendEquation(i.FUNC_ADD),M=Vi,C=Vi),Bt)switch(G){case ys:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case pc:i.blendFunc(i.ONE,i.ONE);break;case mc:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case gc:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:Qt("WebGLState: Invalid blending: ",G);break}else switch(G){case ys:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case pc:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case mc:Qt("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case gc:Qt("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:Qt("WebGLState: Invalid blending: ",G);break}A=null,y=null,T=null,_=null,E.set(0,0,0),V=0,f=G,B=Bt}return}wt=wt||Q,At=At||rt,Yt=Yt||_t,(Q!==M||wt!==C)&&(i.blendEquationSeparate(St[Q],St[wt]),M=Q,C=wt),(rt!==A||_t!==y||At!==T||Yt!==_)&&(i.blendFuncSeparate(Xt[rt],Xt[_t],Xt[At],Xt[Yt]),A=rt,y=_t,T=At,_=Yt),(lt.equals(E)===!1||jt!==V)&&(i.blendColor(lt.r,lt.g,lt.b,jt),E.copy(lt),V=jt),f=G,B=!1}function Ut(G,Q){G.side===hn?ot(i.CULL_FACE):nt(i.CULL_FACE);let rt=G.side===Je;Q&&(rt=!rt),Ht(rt),G.blending===ys&&G.transparent===!1?Tt(ki):Tt(G.blending,G.blendEquation,G.blendSrc,G.blendDst,G.blendEquationAlpha,G.blendSrcAlpha,G.blendDstAlpha,G.blendColor,G.blendAlpha,G.premultipliedAlpha),a.setFunc(G.depthFunc),a.setTest(G.depthTest),a.setMask(G.depthWrite),r.setMask(G.colorWrite);let _t=G.stencilWrite;o.setTest(_t),_t&&(o.setMask(G.stencilWriteMask),o.setFunc(G.stencilFunc,G.stencilRef,G.stencilFuncMask),o.setOp(G.stencilFail,G.stencilZFail,G.stencilZPass)),be(G.polygonOffset,G.polygonOffsetFactor,G.polygonOffsetUnits),G.alphaToCoverage===!0?nt(i.SAMPLE_ALPHA_TO_COVERAGE):ot(i.SAMPLE_ALPHA_TO_COVERAGE)}function Ht(G){F!==G&&(G?i.frontFace(i.CW):i.frontFace(i.CCW),F=G)}function ue(G){G!==Zl?(nt(i.CULL_FACE),G!==P&&(G===dc?i.cullFace(i.BACK):G===Jl?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):ot(i.CULL_FACE),P=G}function Kt(G){G!==S&&(O&&i.lineWidth(G),S=G)}function be(G,Q,rt){G?(nt(i.POLYGON_OFFSET_FILL),(w!==Q||R!==rt)&&(w=Q,R=rt,a.getReversed()&&(Q=-Q,rt=-rt),i.polygonOffset(Q,rt))):ot(i.POLYGON_OFFSET_FILL)}function Se(G){G?nt(i.SCISSOR_TEST):ot(i.SCISSOR_TEST)}function Me(G){G===void 0&&(G=i.TEXTURE0+L-1),z!==G&&(i.activeTexture(G),z=G)}function D(G,Q,rt){rt===void 0&&(z===null?rt=i.TEXTURE0+L-1:rt=z);let _t=Y[rt];_t===void 0&&(_t={type:void 0,texture:void 0},Y[rt]=_t),(_t.type!==G||_t.texture!==Q)&&(z!==rt&&(i.activeTexture(rt),z=rt),i.bindTexture(G,Q||et[G]),_t.type=G,_t.texture=Q)}function Wt(){let G=Y[z];G!==void 0&&G.type!==void 0&&(i.bindTexture(G.type,null),G.type=void 0,G.texture=void 0)}function Jt(){try{i.compressedTexImage2D(...arguments)}catch(G){Qt("WebGLState:",G)}}function pt(){try{i.compressedTexImage3D(...arguments)}catch(G){Qt("WebGLState:",G)}}function st(){try{i.texSubImage2D(...arguments)}catch(G){Qt("WebGLState:",G)}}function kt(){try{i.texSubImage3D(...arguments)}catch(G){Qt("WebGLState:",G)}}function Rt(){try{i.compressedTexSubImage2D(...arguments)}catch(G){Qt("WebGLState:",G)}}function Ot(){try{i.compressedTexSubImage3D(...arguments)}catch(G){Qt("WebGLState:",G)}}function I(){try{i.texStorage2D(...arguments)}catch(G){Qt("WebGLState:",G)}}function v(){try{i.texStorage3D(...arguments)}catch(G){Qt("WebGLState:",G)}}function X(){try{i.texImage2D(...arguments)}catch(G){Qt("WebGLState:",G)}}function ut(){try{i.texImage3D(...arguments)}catch(G){Qt("WebGLState:",G)}}function at(G){return d[G]!==void 0?d[G]:i.getParameter(G)}function yt(G,Q){d[G]!==Q&&(i.pixelStorei(G,Q),d[G]=Q)}function mt(G){U.equals(G)===!1&&(i.scissor(G.x,G.y,G.z,G.w),U.copy(G))}function K(G){W.equals(G)===!1&&(i.viewport(G.x,G.y,G.z,G.w),W.copy(G))}function it(G,Q){let rt=l.get(Q);rt===void 0&&(rt=new WeakMap,l.set(Q,rt));let _t=rt.get(G);_t===void 0&&(_t=i.getUniformBlockIndex(Q,G.name),i.uniformBlockBinding(Q,_t,_t),rt.set(G,_t))}function Mt(G,Q,rt){let wt=l.get(Q).get(G);c[wt]!==rt&&(i.bindBufferBase(i.UNIFORM_BUFFER,wt,rt),c[wt]=rt)}function bt(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),a.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),h={},d={},z=null,Y={},u={},c={},m=new WeakMap,g=[],x=null,p=!1,f=null,M=null,A=null,y=null,C=null,T=null,_=null,E=new se(0,0,0),V=0,B=!1,F=null,P=null,S=null,w=null,R=null,U.set(0,0,i.canvas.width,i.canvas.height),W.set(0,0,i.canvas.width,i.canvas.height),r.reset(),a.reset(),o.reset()}return{buffers:{color:r,depth:a,stencil:o},enable:nt,disable:ot,bindFramebuffer:ct,getBoundFramebuffer:ht,drawBuffers:gt,useProgram:vt,setBlending:Tt,setMaterial:Ut,setFlipSided:Ht,setCullFace:ue,setLineWidth:Kt,setPolygonOffset:be,setScissorTest:Se,activeTexture:Me,bindTexture:D,unbindTexture:Wt,compressedTexImage2D:Jt,compressedTexImage3D:pt,texImage2D:X,texImage3D:ut,pixelStorei:yt,getParameter:at,updateUBOMapping:it,uniformBlockBinding:Mt,texStorage2D:I,texStorage3D:v,texSubImage2D:st,texSubImage3D:kt,compressedTexSubImage2D:Rt,compressedTexSubImage3D:Ot,scissor:mt,viewport:K,reset:bt}}function K0(i,t,e,n,s,r,a){let o=t.has("WEBGL_multisampled_render_to_texture")?t.get("WEBGL_multisampled_render_to_texture"):null,c=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),l=new fe,h=new WeakMap,d=new Set,u,m=new WeakMap,g=new Set,x=new FinalizationRegistry(I=>g.delete(I)),p=!1;try{p=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function f(I,v){return p?new OffscreenCanvas(I,v):zs("canvas")}function M(I,v,X){let ut=1,at=Ot(I);if((at.width>X||at.height>X)&&(ut=X/Math.max(at.width,at.height)),ut<1)if(typeof HTMLImageElement<"u"&&I instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&I instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&I instanceof ImageBitmap||typeof VideoFrame<"u"&&I instanceof VideoFrame){let yt=Math.floor(ut*at.width),mt=Math.floor(ut*at.height);u===void 0&&(u=f(yt,mt));let K=v?f(yt,mt):u;return K.width=yt,K.height=mt,K.getContext("2d").drawImage(I,0,0,yt,mt),ee("WebGLRenderer: Texture has been resized from ("+at.width+"x"+at.height+") to ("+yt+"x"+mt+")."),K}else return"data"in I&&ee("WebGLRenderer: Image in DataTexture is too big ("+at.width+"x"+at.height+")."),I;return I}function A(I){return I.type===An&&(t.has("OES_texture_float_linear")===!1||t.has("EXT_color_buffer_float")===!1)?!1:I.generateMipmaps}function y(I){i.generateMipmap(I)}function C(I){return I.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:I.isWebGL3DRenderTarget?i.TEXTURE_3D:I.isWebGLArrayRenderTarget||I.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function T(I,v,X,ut,at,yt=!1){if(I!==null){if(i[I]!==void 0)return i[I];ee("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+I+"'")}let mt;ut&&(mt=t.get("EXT_texture_norm16"),mt||ee("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let K=v;if(v===i.RED&&(X===i.FLOAT&&(K=i.R32F),X===i.HALF_FLOAT&&(K=i.R16F),X===i.UNSIGNED_BYTE&&(K=i.R8),X===i.UNSIGNED_SHORT&&mt&&(K=mt.R16_EXT),X===i.SHORT&&mt&&(K=mt.R16_SNORM_EXT)),v===i.RED_INTEGER&&(X===i.UNSIGNED_BYTE&&(K=i.R8UI),X===i.UNSIGNED_SHORT&&(K=i.R16UI),X===i.UNSIGNED_INT&&(K=i.R32UI),X===i.BYTE&&(K=i.R8I),X===i.SHORT&&(K=i.R16I),X===i.INT&&(K=i.R32I)),v===i.RG&&(X===i.FLOAT&&(K=i.RG32F),X===i.HALF_FLOAT&&(K=i.RG16F),X===i.UNSIGNED_BYTE&&(K=i.RG8),X===i.UNSIGNED_SHORT&&mt&&(K=mt.RG16_EXT),X===i.SHORT&&mt&&(K=mt.RG16_SNORM_EXT)),v===i.RG_INTEGER&&(X===i.UNSIGNED_BYTE&&(K=i.RG8UI),X===i.UNSIGNED_SHORT&&(K=i.RG16UI),X===i.UNSIGNED_INT&&(K=i.RG32UI),X===i.BYTE&&(K=i.RG8I),X===i.SHORT&&(K=i.RG16I),X===i.INT&&(K=i.RG32I)),v===i.RGB_INTEGER&&(X===i.UNSIGNED_BYTE&&(K=i.RGB8UI),X===i.UNSIGNED_SHORT&&(K=i.RGB16UI),X===i.UNSIGNED_INT&&(K=i.RGB32UI),X===i.BYTE&&(K=i.RGB8I),X===i.SHORT&&(K=i.RGB16I),X===i.INT&&(K=i.RGB32I)),v===i.RGBA_INTEGER&&(X===i.UNSIGNED_BYTE&&(K=i.RGBA8UI),X===i.UNSIGNED_SHORT&&(K=i.RGBA16UI),X===i.UNSIGNED_INT&&(K=i.RGBA32UI),X===i.BYTE&&(K=i.RGBA8I),X===i.SHORT&&(K=i.RGBA16I),X===i.INT&&(K=i.RGBA32I)),v===i.RGB&&(X===i.UNSIGNED_SHORT&&mt&&(K=mt.RGB16_EXT),X===i.SHORT&&mt&&(K=mt.RGB16_SNORM_EXT),X===i.UNSIGNED_INT_5_9_9_9_REV&&(K=i.RGB9_E5),X===i.UNSIGNED_INT_10F_11F_11F_REV&&(K=i.R11F_G11F_B10F)),v===i.RGBA){let it=yt?Bs:ve.getTransfer(at);X===i.FLOAT&&(K=i.RGBA32F),X===i.HALF_FLOAT&&(K=i.RGBA16F),X===i.UNSIGNED_BYTE&&(K=it===we?i.SRGB8_ALPHA8:i.RGBA8),X===i.UNSIGNED_SHORT&&mt&&(K=mt.RGBA16_EXT),X===i.SHORT&&mt&&(K=mt.RGBA16_SNORM_EXT),X===i.UNSIGNED_SHORT_4_4_4_4&&(K=i.RGBA4),X===i.UNSIGNED_SHORT_5_5_5_1&&(K=i.RGB5_A1)}return(K===i.R16F||K===i.R32F||K===i.RG16F||K===i.RG32F||K===i.RGBA16F||K===i.RGBA32F)&&t.get("EXT_color_buffer_float"),K}function _(I,v){let X;return I?v===null||v===Bn||v===Hi?X=i.DEPTH24_STENCIL8:v===An?X=i.DEPTH32F_STENCIL8:v===bs&&(X=i.DEPTH24_STENCIL8,ee("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):v===null||v===Bn||v===Hi?X=i.DEPTH_COMPONENT24:v===An?X=i.DEPTH_COMPONENT32F:v===bs&&(X=i.DEPTH_COMPONENT16),X}function E(I,v){return A(I)===!0||I.isFramebufferTexture&&I.minFilter!==Ne&&I.minFilter!==Ve?Math.log2(Math.max(v.width,v.height))+1:I.mipmaps.length>0?I.mipmaps.length:I.isCompressedTexture&&Array.isArray(I.image)?v.mipmaps.length:1}function V(I){let v=new WeakRef(I);n.get(I).__ref=v,g.add(v),x.register(I,v,v)}function B(I){let v=n.get(I).__ref;v!==void 0&&(g.delete(v),x.unregister(v))}function F(I){S(I.target)}function P(I){w(I.target)}function S(I){I.removeEventListener("dispose",F),B(I),L(I),I.isVideoTexture&&h.delete(I),I.isHTMLTexture&&d.delete(I)}function w(I){I.removeEventListener("dispose",P),B(I),k(I)}function R(){for(let I of g){let v=I.deref();v!==void 0&&(v.isRenderTarget===!0?w(v):S(v))}g.clear(),d.clear()}function L(I){let v=n.get(I);if(v.__webglInit===void 0)return;let X=I.source,ut=m.get(X);if(ut){let at=ut[v.__cacheKey];at.usedTimes--,at.usedTimes===0&&O(I),Object.keys(ut).length===0&&m.delete(X)}n.remove(I)}function O(I){let v=n.get(I);i.deleteTexture(v.__webglTexture);let X=I.source,ut=m.get(X);delete ut[v.__cacheKey],a.memory.textures--}function k(I){let v=n.get(I);v.__depthDisposeCallback&&v.__depthDisposeCallback();let X=I.depthTexture;if(X&&X.renderTarget===I&&S(X),I.isWebGLCubeRenderTarget)for(let at=0;at<6;at++){if(Array.isArray(v.__webglFramebuffer[at]))for(let yt=0;yt<v.__webglFramebuffer[at].length;yt++)i.deleteFramebuffer(v.__webglFramebuffer[at][yt]);else i.deleteFramebuffer(v.__webglFramebuffer[at]);v.__webglDepthbuffer&&i.deleteRenderbuffer(v.__webglDepthbuffer[at])}else{if(Array.isArray(v.__webglFramebuffer))for(let at=0;at<v.__webglFramebuffer.length;at++)i.deleteFramebuffer(v.__webglFramebuffer[at]);else i.deleteFramebuffer(v.__webglFramebuffer);if(v.__webglDepthbuffer&&i.deleteRenderbuffer(v.__webglDepthbuffer),v.__webglMultisampledFramebuffer&&i.deleteFramebuffer(v.__webglMultisampledFramebuffer),v.__webglColorRenderbuffer)for(let at=0;at<v.__webglColorRenderbuffer.length;at++)v.__webglColorRenderbuffer[at]&&i.deleteRenderbuffer(v.__webglColorRenderbuffer[at]);v.__webglDepthRenderbuffer&&i.deleteRenderbuffer(v.__webglDepthRenderbuffer)}let ut=I.textures;for(let at=0,yt=ut.length;at<yt;at++){let mt=n.get(ut[at]);mt.__webglTexture&&(i.deleteTexture(mt.__webglTexture),a.memory.textures--),n.remove(ut[at])}n.remove(I)}let N=0;function z(){N=0}function Y(){return N}function j(I){N=I}function dt(){let I=N;return I>=s.maxTextures&&ee("WebGLTextures: Trying to use "+(I+1)+" texture units while this GPU supports only "+s.maxTextures),N+=1,I}function U(I){let v=[];return v.push(I.wrapS),v.push(I.wrapT),v.push(I.wrapR||0),v.push(I.magFilter),v.push(I.minFilter),v.push(I.anisotropy),v.push(I.internalFormat),v.push(I.format),v.push(I.type),v.push(I.generateMipmaps),v.push(I.mipmapsAutoUpdate),v.push(I.premultiplyAlpha),v.push(I.flipY),v.push(I.unpackAlignment),v.push(I.colorSpace),v.join()}function W(I,v){let X=n.get(I);if(I.isVideoTexture&&kt(I),I.isRenderTargetTexture===!1&&I.isExternalTexture!==!0&&I.version>0&&X.__version!==I.version){let ut=I.image;if(ut===null)ee("WebGLRenderer: Texture marked for update but no image data found.");else if(ut.complete===!1)ee("WebGLRenderer: Texture marked for update but image is incomplete");else{Tt(X,I,v);return}}else I.isExternalTexture&&(X.__webglTexture=I.sourceTexture?I.sourceTexture:null);e.bindTexture(i.TEXTURE_2D,X.__webglTexture,i.TEXTURE0+v)}function q(I,v){let X=n.get(I);if(I.isRenderTargetTexture===!1&&I.version>0&&X.__version!==I.version){Tt(X,I,v);return}else I.isExternalTexture&&(X.__webglTexture=I.sourceTexture?I.sourceTexture:null);e.bindTexture(i.TEXTURE_2D_ARRAY,X.__webglTexture,i.TEXTURE0+v)}function et(I,v){let X=n.get(I);if(I.isRenderTargetTexture===!1&&I.version>0&&X.__version!==I.version){Tt(X,I,v);return}e.bindTexture(i.TEXTURE_3D,X.__webglTexture,i.TEXTURE0+v)}function nt(I,v){let X=n.get(I);if(I.version>0&&X.__version!==I.version){Ut(X,I,v);return}e.bindTexture(i.TEXTURE_CUBE_MAP,X.__webglTexture,i.TEXTURE0+v)}let ot={[xi]:i.REPEAT,[bn]:i.CLAMP_TO_EDGE,[la]:i.MIRRORED_REPEAT},ct={[Ne]:i.NEAREST,[Da]:i.NEAREST_MIPMAP_NEAREST,[Ec]:i.NEAREST_MIPMAP_LINEAR,[Ve]:i.LINEAR,[_h]:i.LINEAR_MIPMAP_NEAREST,[li]:i.LINEAR_MIPMAP_LINEAR},ht={[yh]:i.NEVER,[Oc]:i.ALWAYS,[bh]:i.LESS,[Uc]:i.LEQUAL,[Sh]:i.EQUAL,[Fc]:i.GEQUAL,[Th]:i.GREATER,[wh]:i.NOTEQUAL};function gt(I,v){let X=v.magFilter,ut=v.minFilter;if(v.type===An&&v.format!==Xn&&v.format!==$n&&t.has("OES_texture_float_linear")===!1&&((X!==Ne||ut!==Ne&&ut!==Da)&&Tn("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),X=Ne,ut=ut!==Ne&&ut!==Ve&&v.mipmaps.length>0?Da:Ne),i.texParameteri(I,i.TEXTURE_WRAP_S,ot[v.wrapS]),i.texParameteri(I,i.TEXTURE_WRAP_T,ot[v.wrapT]),(I===i.TEXTURE_3D||I===i.TEXTURE_2D_ARRAY)&&i.texParameteri(I,i.TEXTURE_WRAP_R,ot[v.wrapR]),i.texParameteri(I,i.TEXTURE_MAG_FILTER,ct[X]),i.texParameteri(I,i.TEXTURE_MIN_FILTER,ct[ut]),v.compareFunction&&(i.texParameteri(I,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(I,i.TEXTURE_COMPARE_FUNC,ht[v.compareFunction])),t.has("EXT_texture_filter_anisotropic")===!0){if(v.magFilter===Ne||v.minFilter!==Ec&&v.minFilter!==li||v.type===An&&t.has("OES_texture_float_linear")===!1)return;if(v.anisotropy>1||n.get(v).__currentAnisotropy){let at=t.get("EXT_texture_filter_anisotropic");i.texParameterf(I,at.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(v.anisotropy,s.getMaxAnisotropy())),n.get(v).__currentAnisotropy=v.anisotropy}}}function vt(I,v){let X=!1;I.__webglInit===void 0&&(I.__webglInit=!0,v.addEventListener("dispose",F),V(v));let ut=v.source,at=m.get(ut);at===void 0&&(at={},m.set(ut,at));let yt=U(v);if(yt!==I.__cacheKey){at[yt]===void 0&&(at[yt]={texture:i.createTexture(),usedTimes:0},a.memory.textures++,X=!0),at[yt].usedTimes++;let mt=at[I.__cacheKey];mt!==void 0&&(at[I.__cacheKey].usedTimes--,mt.usedTimes===0&&O(v)),I.__cacheKey=yt,I.__webglTexture=at[yt].texture}return X}function St(I,v,X){return Math.floor(Math.floor(I/X)/v)}function Xt(I,v,X,ut){let yt=I.updateRanges;if(yt.length===0)e.texSubImage2D(i.TEXTURE_2D,0,0,0,v.width,v.height,X,ut,v.data);else{yt.sort((bt,G)=>bt.start-G.start);let mt=0;for(let bt=1;bt<yt.length;bt++){let G=yt[mt],Q=yt[bt],rt=G.start+G.count,_t=St(Q.start,v.width,4),wt=St(G.start,v.width,4);Q.start<=rt+1&&_t===wt&&St(Q.start+Q.count-1,v.width,4)===_t?G.count=Math.max(G.count,Q.start+Q.count-G.start):(++mt,yt[mt]=Q)}yt.length=mt+1;let K=e.getParameter(i.UNPACK_ROW_LENGTH),it=e.getParameter(i.UNPACK_SKIP_PIXELS),Mt=e.getParameter(i.UNPACK_SKIP_ROWS);e.pixelStorei(i.UNPACK_ROW_LENGTH,v.width);for(let bt=0,G=yt.length;bt<G;bt++){let Q=yt[bt],rt=Math.floor(Q.start/4),_t=Math.ceil(Q.count/4),wt=rt%v.width,At=Math.floor(rt/v.width),Yt=_t,lt=1;e.pixelStorei(i.UNPACK_SKIP_PIXELS,wt),e.pixelStorei(i.UNPACK_SKIP_ROWS,At),e.texSubImage2D(i.TEXTURE_2D,0,wt,At,Yt,lt,X,ut,v.data)}I.clearUpdateRanges(),e.pixelStorei(i.UNPACK_ROW_LENGTH,K),e.pixelStorei(i.UNPACK_SKIP_PIXELS,it),e.pixelStorei(i.UNPACK_SKIP_ROWS,Mt)}}function Tt(I,v,X){let ut=i.TEXTURE_2D;(v.isDataArrayTexture||v.isCompressedArrayTexture)&&(ut=i.TEXTURE_2D_ARRAY),v.isData3DTexture&&(ut=i.TEXTURE_3D);let at=vt(I,v),yt=v.source;e.bindTexture(ut,I.__webglTexture,i.TEXTURE0+X);let mt=n.get(yt);if(yt.version!==mt.__version||at===!0){if(e.activeTexture(i.TEXTURE0+X),(typeof ImageBitmap<"u"&&v.image instanceof ImageBitmap)===!1){let lt=ve.getPrimaries(ve.workingColorSpace),jt=v.colorSpace===hi?null:ve.getPrimaries(v.colorSpace),Bt=v.colorSpace===hi||lt===jt?i.NONE:i.BROWSER_DEFAULT_WEBGL;e.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,v.flipY),e.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,v.premultiplyAlpha),e.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Bt)}e.pixelStorei(i.UNPACK_ALIGNMENT,v.unpackAlignment);let it=M(v.image,!1,s.maxTextureSize);it=Rt(v,it);let Mt=r.convert(v.format,v.colorSpace),bt=r.convert(v.type),G=T(v.internalFormat,Mt,bt,v.normalized,v.colorSpace,v.isVideoTexture);gt(ut,v);let Q,rt=v.mipmaps,_t=v.isVideoTexture!==!0,wt=mt.__version===void 0||at===!0,At=yt.dataReady,Yt=E(v,it);if(v.isDepthTexture)G=_(v.format===$n,v.type),wt&&(_t?e.texStorage2D(i.TEXTURE_2D,1,G,it.width,it.height):e.texImage2D(i.TEXTURE_2D,0,G,it.width,it.height,0,Mt,bt,null));else if(v.isDataTexture)if(rt.length>0){_t&&wt&&e.texStorage2D(i.TEXTURE_2D,Yt,G,rt[0].width,rt[0].height);for(let lt=0,jt=rt.length;lt<jt;lt++)Q=rt[lt],_t?At&&e.texSubImage2D(i.TEXTURE_2D,lt,0,0,Q.width,Q.height,Mt,bt,Q.data):e.texImage2D(i.TEXTURE_2D,lt,G,Q.width,Q.height,0,Mt,bt,Q.data);v.generateMipmaps=!1}else _t?(wt&&e.texStorage2D(i.TEXTURE_2D,Yt,G,it.width,it.height),At&&Xt(v,it,Mt,bt)):e.texImage2D(i.TEXTURE_2D,0,G,it.width,it.height,0,Mt,bt,it.data);else if(v.isCompressedTexture)if(v.isCompressedArrayTexture){_t&&wt&&e.texStorage3D(i.TEXTURE_2D_ARRAY,Yt,G,rt[0].width,rt[0].height,it.depth);for(let lt=0,jt=rt.length;lt<jt;lt++)if(Q=rt[lt],v.format!==Gn)if(Mt!==null)if(_t){if(At)if(v.layerUpdates.size>0){let Bt=Wc(Q.width,Q.height,v.format,v.type);for(let It of v.layerUpdates){let ce=Q.data.subarray(It*Bt/Q.data.BYTES_PER_ELEMENT,(It+1)*Bt/Q.data.BYTES_PER_ELEMENT);e.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,lt,0,0,It,Q.width,Q.height,1,Mt,ce)}}else e.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,lt,0,0,0,Q.width,Q.height,it.depth,Mt,Q.data)}else e.compressedTexImage3D(i.TEXTURE_2D_ARRAY,lt,G,Q.width,Q.height,it.depth,0,Q.data,0,0);else ee("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else _t?At&&e.texSubImage3D(i.TEXTURE_2D_ARRAY,lt,0,0,0,Q.width,Q.height,it.depth,Mt,bt,Q.data):e.texImage3D(i.TEXTURE_2D_ARRAY,lt,G,Q.width,Q.height,it.depth,0,Mt,bt,Q.data);v.layerUpdates.size>0&&v.clearLayerUpdates()}else{_t&&wt&&e.texStorage2D(i.TEXTURE_2D,Yt,G,rt[0].width,rt[0].height);for(let lt=0,jt=rt.length;lt<jt;lt++)Q=rt[lt],v.format!==Gn?Mt!==null?_t?At&&e.compressedTexSubImage2D(i.TEXTURE_2D,lt,0,0,Q.width,Q.height,Mt,Q.data):e.compressedTexImage2D(i.TEXTURE_2D,lt,G,Q.width,Q.height,0,Q.data):ee("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):_t?At&&e.texSubImage2D(i.TEXTURE_2D,lt,0,0,Q.width,Q.height,Mt,bt,Q.data):e.texImage2D(i.TEXTURE_2D,lt,G,Q.width,Q.height,0,Mt,bt,Q.data)}else if(v.isDataArrayTexture)if(_t){if(wt&&e.texStorage3D(i.TEXTURE_2D_ARRAY,Yt,G,it.width,it.height,it.depth),At)if(v.layerUpdates.size>0){let lt=Wc(it.width,it.height,v.format,v.type);for(let jt of v.layerUpdates){let Bt=it.data.subarray(jt*lt/it.data.BYTES_PER_ELEMENT,(jt+1)*lt/it.data.BYTES_PER_ELEMENT);e.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,jt,it.width,it.height,1,Mt,bt,Bt)}v.clearLayerUpdates()}else e.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,it.width,it.height,it.depth,Mt,bt,it.data)}else e.texImage3D(i.TEXTURE_2D_ARRAY,0,G,it.width,it.height,it.depth,0,Mt,bt,it.data);else if(v.isData3DTexture)_t?(wt&&e.texStorage3D(i.TEXTURE_3D,Yt,G,it.width,it.height,it.depth),At&&e.texSubImage3D(i.TEXTURE_3D,0,0,0,0,it.width,it.height,it.depth,Mt,bt,it.data)):e.texImage3D(i.TEXTURE_3D,0,G,it.width,it.height,it.depth,0,Mt,bt,it.data);else if(v.isFramebufferTexture){if(wt)if(_t)e.texStorage2D(i.TEXTURE_2D,Yt,G,it.width,it.height);else{let lt=it.width,jt=it.height;for(let Bt=0;Bt<Yt;Bt++)e.texImage2D(i.TEXTURE_2D,Bt,G,lt,jt,0,Mt,bt,null),lt>>=1,jt>>=1}}else if(v.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let lt=i.canvas;if(lt.getAttribute("content")!=="drawable"&&lt.setAttribute("content","drawable"),it.hasAttribute("drawable")||it.setAttribute("drawable",""),it.parentNode!==lt){lt.appendChild(it),d.add(v),lt.onpaint=ce=>{let ze=ce.changedElements;for(let Rn of d)ze.includes(Rn.image)&&(Rn.needsUpdate=!0)},lt.requestPaint();return}let jt;try{jt=lt.getElementImageDefaultSize(it)}catch(ce){if(ce.name!=="InvalidStateError")throw ce;lt.requestPaint();return}let Bt=Math.ceil(jt.width),It=Math.ceil(jt.height);if(Bt===0||It===0)return;(wt||I.__width!==Bt||I.__height!==It)&&(e.texImage2D(i.TEXTURE_2D,0,i.RGBA8,Bt,It,0,i.RGBA,i.UNSIGNED_BYTE,null),I.__width=Bt,I.__height=It),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,it,{width:Bt,height:It}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(rt.length>0){if(_t&&wt){let lt=Ot(rt[0]);e.texStorage2D(i.TEXTURE_2D,Yt,G,lt.width,lt.height)}for(let lt=0,jt=rt.length;lt<jt;lt++)Q=rt[lt],_t?At&&e.texSubImage2D(i.TEXTURE_2D,lt,0,0,Mt,bt,Q):e.texImage2D(i.TEXTURE_2D,lt,G,Mt,bt,Q);v.generateMipmaps=!1}else if(_t){if(wt){let lt=Ot(it);e.texStorage2D(i.TEXTURE_2D,Yt,G,lt.width,lt.height)}At&&e.texSubImage2D(i.TEXTURE_2D,0,0,0,Mt,bt,it)}else e.texImage2D(i.TEXTURE_2D,0,G,Mt,bt,it);A(v)&&v.mipmapsAutoUpdate===!0&&y(ut),mt.__version=yt.version,v.onUpdate&&v.onUpdate(v)}I.__version=v.version}function Ut(I,v,X){if(v.image.length!==6)return;let ut=vt(I,v),at=v.source;e.bindTexture(i.TEXTURE_CUBE_MAP,I.__webglTexture,i.TEXTURE0+X);let yt=n.get(at);if(at.version!==yt.__version||ut===!0){e.activeTexture(i.TEXTURE0+X);let mt=ve.getPrimaries(ve.workingColorSpace),K=v.colorSpace===hi?null:ve.getPrimaries(v.colorSpace),it=v.colorSpace===hi||mt===K?i.NONE:i.BROWSER_DEFAULT_WEBGL;e.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,v.flipY),e.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,v.premultiplyAlpha),e.pixelStorei(i.UNPACK_ALIGNMENT,v.unpackAlignment),e.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,it);let Mt=v.isCompressedTexture||v.image[0].isCompressedTexture,bt=v.image[0]&&v.image[0].isDataTexture,G=[];for(let It=0;It<6;It++)!Mt&&!bt?G[It]=M(v.image[It],!0,s.maxCubemapSize):G[It]=bt?v.image[It].image:v.image[It],G[It]=Rt(v,G[It]);let Q=G[0],rt=r.convert(v.format,v.colorSpace),_t=r.convert(v.type),wt=T(v.internalFormat,rt,_t,v.normalized,v.colorSpace),At=v.isVideoTexture!==!0,Yt=yt.__version===void 0||ut===!0,lt=at.dataReady,jt=E(v,Q);gt(i.TEXTURE_CUBE_MAP,v);let Bt;if(v.isDepthTexture){if(wt=_(v.format===$n,v.type),Yt)if(At)e.texStorage2D(i.TEXTURE_CUBE_MAP,1,wt,Q.width,Q.height);else for(let It=0;It<6;It++)e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,wt,Q.width,Q.height,0,rt,_t,null)}else if(Mt){At&&Yt&&e.texStorage2D(i.TEXTURE_CUBE_MAP,jt,wt,Q.width,Q.height);for(let It=0;It<6;It++){Bt=G[It].mipmaps;for(let ce=0;ce<Bt.length;ce++){let ze=Bt[ce];v.format!==Gn?rt!==null?At?lt&&e.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,ce,0,0,ze.width,ze.height,rt,ze.data):e.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,ce,wt,ze.width,ze.height,0,ze.data):ee("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,ce,0,0,ze.width,ze.height,rt,_t,ze.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,ce,wt,ze.width,ze.height,0,rt,_t,ze.data)}}}else{if(Bt=v.mipmaps,At&&Yt){Bt.length>0&&jt++;let It=Ot(G[0]);e.texStorage2D(i.TEXTURE_CUBE_MAP,jt,wt,It.width,It.height)}for(let It=0;It<6;It++)if(bt){At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,0,0,G[It].width,G[It].height,rt,_t,G[It].data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,wt,G[It].width,G[It].height,0,rt,_t,G[It].data);for(let ce=0;ce<Bt.length;ce++){let Rn=Bt[ce].image[It].image;At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,ce+1,0,0,Rn.width,Rn.height,rt,_t,Rn.data):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,ce+1,wt,Rn.width,Rn.height,0,rt,_t,Rn.data)}}else{At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,0,0,rt,_t,G[It]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,0,wt,rt,_t,G[It]);for(let ce=0;ce<Bt.length;ce++){let ze=Bt[ce];At?lt&&e.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,ce+1,0,0,rt,_t,ze.image[It]):e.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+It,ce+1,wt,rt,_t,ze.image[It])}}}A(v)&&v.mipmapsAutoUpdate===!0&&y(i.TEXTURE_CUBE_MAP),yt.__version=at.version,v.onUpdate&&v.onUpdate(v)}I.__version=v.version}function Ht(I,v,X,ut,at,yt){let mt=r.convert(X.format,X.colorSpace),K=r.convert(X.type),it=T(X.internalFormat,mt,K,X.normalized,X.colorSpace),Mt=n.get(v),bt=n.get(X);if(bt.__renderTarget=v,!Mt.__hasExternalTextures){let G=Math.max(1,v.width>>yt),Q=Math.max(1,v.height>>yt);at===i.TEXTURE_3D||at===i.TEXTURE_2D_ARRAY?e.texImage3D(at,yt,it,G,Q,v.depth,0,mt,K,null):e.texImage2D(at,yt,it,G,Q,0,mt,K,null)}e.bindFramebuffer(i.FRAMEBUFFER,I),st(v)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ut,at,bt.__webglTexture,0,pt(v)):(at===i.TEXTURE_2D||at>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&at<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,ut,at,bt.__webglTexture,yt),e.bindFramebuffer(i.FRAMEBUFFER,null)}function ue(I,v,X){if(i.bindRenderbuffer(i.RENDERBUFFER,I),v.depthBuffer){let ut=v.depthTexture,at=ut&&ut.isDepthTexture?ut.type:null,yt=_(v.stencilBuffer,at),mt=v.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;st(v)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,pt(v),yt,v.width,v.height):X?i.renderbufferStorageMultisample(i.RENDERBUFFER,pt(v),yt,v.width,v.height):i.renderbufferStorage(i.RENDERBUFFER,yt,v.width,v.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,mt,i.RENDERBUFFER,I)}else{let ut=v.textures;for(let at=0;at<ut.length;at++){let yt=ut[at],mt=r.convert(yt.format,yt.colorSpace),K=r.convert(yt.type),it=T(yt.internalFormat,mt,K,yt.normalized,yt.colorSpace);st(v)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,pt(v),it,v.width,v.height):X?i.renderbufferStorageMultisample(i.RENDERBUFFER,pt(v),it,v.width,v.height):i.renderbufferStorage(i.RENDERBUFFER,it,v.width,v.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function Kt(I,v,X){let ut=v.isWebGLCubeRenderTarget===!0;if(e.bindFramebuffer(i.FRAMEBUFFER,I),!(v.depthTexture&&v.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let at=n.get(v.depthTexture);at.__renderTarget=v;let yt=ut?v.depthTexture.image[0]:v.depthTexture.image;(!at.__webglTexture||yt.width!==v.width||yt.height!==v.height)&&(yt.width=v.width,yt.height=v.height,v.depthTexture.needsUpdate=!0),ut?nt(v.depthTexture,0):W(v.depthTexture,0);let mt=at.__webglTexture,K=pt(v),it=ut?i.TEXTURE_CUBE_MAP_POSITIVE_X+X:i.TEXTURE_2D,Mt=v.depthTexture.format===$n?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(v.depthTexture.format===Xn)st(v)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,Mt,it,mt,0,K):i.framebufferTexture2D(i.FRAMEBUFFER,Mt,it,mt,0);else if(v.depthTexture.format===$n)st(v)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,Mt,it,mt,0,K):i.framebufferTexture2D(i.FRAMEBUFFER,Mt,it,mt,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function be(I){let v=n.get(I),X=I.isWebGLCubeRenderTarget===!0;if(v.__boundDepthTexture!==I.depthTexture){let ut=I.depthTexture;if(v.__depthDisposeCallback&&v.__depthDisposeCallback(),ut){let at=()=>{delete v.__boundDepthTexture,delete v.__depthDisposeCallback,ut.removeEventListener("dispose",at)};ut.addEventListener("dispose",at),v.__depthDisposeCallback=at}v.__boundDepthTexture=ut}if(I.depthTexture&&!v.__autoAllocateDepthBuffer)if(X)for(let ut=0;ut<6;ut++)Kt(v.__webglFramebuffer[ut],I,ut);else I.texture.mipmaps.length>0?Kt(v.__webglFramebuffer[0],I,0):Kt(v.__webglFramebuffer,I,0);else if(X){v.__webglDepthbuffer=[];for(let ut=0;ut<6;ut++)if(e.bindFramebuffer(i.FRAMEBUFFER,v.__webglFramebuffer[ut]),v.__webglDepthbuffer[ut]===void 0)v.__webglDepthbuffer[ut]=i.createRenderbuffer(),ue(v.__webglDepthbuffer[ut],I,!1);else{let at=I.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,yt=v.__webglDepthbuffer[ut];i.bindRenderbuffer(i.RENDERBUFFER,yt),i.framebufferRenderbuffer(i.FRAMEBUFFER,at,i.RENDERBUFFER,yt)}}else if(I.texture.mipmaps.length>0?e.bindFramebuffer(i.FRAMEBUFFER,v.__webglFramebuffer[0]):e.bindFramebuffer(i.FRAMEBUFFER,v.__webglFramebuffer),v.__webglDepthbuffer===void 0)v.__webglDepthbuffer=i.createRenderbuffer(),ue(v.__webglDepthbuffer,I,!1);else{let at=I.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,yt=v.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,yt),i.framebufferRenderbuffer(i.FRAMEBUFFER,at,i.RENDERBUFFER,yt)}e.bindFramebuffer(i.FRAMEBUFFER,null)}function Se(I,v,X){let ut=n.get(I);v!==void 0&&Ht(ut.__webglFramebuffer,I,I.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),X!==void 0&&be(I)}function Me(I){let v=I.texture,X=n.get(I),ut=n.get(v);I.addEventListener("dispose",P),V(I);let at=I.textures,yt=I.isWebGLCubeRenderTarget===!0,mt=at.length>1;if(mt||(ut.__webglTexture===void 0&&(ut.__webglTexture=i.createTexture()),ut.__version=v.version,a.memory.textures++),yt){X.__webglFramebuffer=[];for(let K=0;K<6;K++)if(v.mipmaps.length>0){X.__webglFramebuffer[K]=[];for(let it=0;it<v.mipmaps.length;it++)X.__webglFramebuffer[K][it]=i.createFramebuffer()}else X.__webglFramebuffer[K]=i.createFramebuffer()}else{if(v.mipmaps.length>0){X.__webglFramebuffer=[];for(let K=0;K<v.mipmaps.length;K++)X.__webglFramebuffer[K]=i.createFramebuffer()}else X.__webglFramebuffer=i.createFramebuffer();if(mt)for(let K=0,it=at.length;K<it;K++){let Mt=n.get(at[K]);Mt.__webglTexture===void 0&&(Mt.__webglTexture=i.createTexture(),a.memory.textures++)}if(I.samples>0&&st(I)===!1){X.__webglMultisampledFramebuffer=i.createFramebuffer(),X.__webglColorRenderbuffer=[],e.bindFramebuffer(i.FRAMEBUFFER,X.__webglMultisampledFramebuffer);for(let K=0;K<at.length;K++){let it=at[K];X.__webglColorRenderbuffer[K]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,X.__webglColorRenderbuffer[K]);let Mt=r.convert(it.format,it.colorSpace),bt=r.convert(it.type),G=T(it.internalFormat,Mt,bt,it.normalized,it.colorSpace,I.isXRRenderTarget===!0),Q=pt(I);i.renderbufferStorageMultisample(i.RENDERBUFFER,Q,G,I.width,I.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+K,i.RENDERBUFFER,X.__webglColorRenderbuffer[K])}i.bindRenderbuffer(i.RENDERBUFFER,null),I.depthBuffer&&(X.__webglDepthRenderbuffer=i.createRenderbuffer(),ue(X.__webglDepthRenderbuffer,I,!0)),e.bindFramebuffer(i.FRAMEBUFFER,null)}}if(yt){e.bindTexture(i.TEXTURE_CUBE_MAP,ut.__webglTexture),gt(i.TEXTURE_CUBE_MAP,v);for(let K=0;K<6;K++)if(v.mipmaps.length>0)for(let it=0;it<v.mipmaps.length;it++)Ht(X.__webglFramebuffer[K][it],I,v,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+K,it);else Ht(X.__webglFramebuffer[K],I,v,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+K,0);A(v)?y(i.TEXTURE_CUBE_MAP):v.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,v.mipmaps.length-1),e.unbindTexture()}else if(mt){for(let K=0,it=at.length;K<it;K++){let Mt=at[K],bt=n.get(Mt),G=i.TEXTURE_2D;(I.isWebGL3DRenderTarget||I.isWebGLArrayRenderTarget)&&(G=I.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),e.bindTexture(G,bt.__webglTexture),gt(G,Mt),Ht(X.__webglFramebuffer,I,Mt,i.COLOR_ATTACHMENT0+K,G,0),A(Mt)&&y(G)}e.unbindTexture()}else{let K=i.TEXTURE_2D;if((I.isWebGL3DRenderTarget||I.isWebGLArrayRenderTarget)&&(K=I.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),e.bindTexture(K,ut.__webglTexture),gt(K,v),v.mipmaps.length>0)for(let it=0;it<v.mipmaps.length;it++)Ht(X.__webglFramebuffer[it],I,v,i.COLOR_ATTACHMENT0,K,it);else Ht(X.__webglFramebuffer,I,v,i.COLOR_ATTACHMENT0,K,0);A(v)?y(K):v.mipmaps.length>0&&i.texParameteri(K,i.TEXTURE_MAX_LEVEL,v.mipmaps.length-1),e.unbindTexture()}I.depthBuffer&&be(I)}function D(I){let v=I.textures;for(let X=0,ut=v.length;X<ut;X++){let at=v[X];if(A(at)&&at.mipmapsAutoUpdate===!0){let yt=C(I),mt=n.get(at).__webglTexture;e.bindTexture(yt,mt),y(yt),e.unbindTexture()}}}let Wt=[];function Jt(I){if(I.samples>0){if(st(I)===!1){let v=I.textures,X=I.width,ut=I.height,at=i.COLOR_BUFFER_BIT,yt=I.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,mt=n.get(I),K=v.length>1;if(K)for(let Mt=0;Mt<v.length;Mt++)e.bindFramebuffer(i.FRAMEBUFFER,mt.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Mt,i.RENDERBUFFER,null),e.bindFramebuffer(i.FRAMEBUFFER,mt.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+Mt,i.TEXTURE_2D,null,0);e.bindFramebuffer(i.READ_FRAMEBUFFER,mt.__webglMultisampledFramebuffer),I.texture.mipmaps.length>0?e.bindFramebuffer(i.DRAW_FRAMEBUFFER,mt.__webglFramebuffer[0]):e.bindFramebuffer(i.DRAW_FRAMEBUFFER,mt.__webglFramebuffer);for(let Mt=0;Mt<v.length;Mt++){if(I.resolveDepthBuffer&&(I.depthBuffer&&(at|=i.DEPTH_BUFFER_BIT),I.stencilBuffer&&I.resolveStencilBuffer&&(at|=i.STENCIL_BUFFER_BIT)),K){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,mt.__webglColorRenderbuffer[Mt]);let bt=n.get(v[Mt]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,bt,0)}i.blitFramebuffer(0,0,X,ut,0,0,X,ut,at,i.NEAREST),c===!0&&(Wt.length=0,Wt.push(i.COLOR_ATTACHMENT0+Mt),I.depthBuffer&&I.storeMultisampledDepthBuffer===!1&&Wt.push(yt),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,Wt))}if(e.bindFramebuffer(i.READ_FRAMEBUFFER,null),e.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),K)for(let Mt=0;Mt<v.length;Mt++){e.bindFramebuffer(i.FRAMEBUFFER,mt.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Mt,i.RENDERBUFFER,mt.__webglColorRenderbuffer[Mt]);let bt=n.get(v[Mt]).__webglTexture;e.bindFramebuffer(i.FRAMEBUFFER,mt.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+Mt,i.TEXTURE_2D,bt,0)}e.bindFramebuffer(i.DRAW_FRAMEBUFFER,mt.__webglMultisampledFramebuffer)}else if(I.depthBuffer&&I.storeMultisampledDepthBuffer===!1&&c){let v=I.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[v])}}}function pt(I){return Math.min(s.maxSamples,I.samples)}function st(I){let v=n.get(I);return I.samples>0&&t.has("WEBGL_multisampled_render_to_texture")===!0&&v.__useRenderToTexture!==!1}function kt(I){let v=a.render.frame;h.get(I)!==v&&(h.set(I,v),I.update())}function Rt(I,v){let X=I.colorSpace,ut=I.format,at=I.type;return I.isCompressedTexture===!0||I.isVideoTexture===!0||X!==Fn&&X!==hi&&(ve.getTransfer(X)===we?(ut!==Gn||at!==un)&&ee("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):Qt("WebGLTextures: Unsupported texture color space:",X)),v}function Ot(I){return typeof HTMLImageElement<"u"&&I instanceof HTMLImageElement?(l.width=I.naturalWidth||I.width,l.height=I.naturalHeight||I.height):typeof VideoFrame<"u"&&I instanceof VideoFrame?(l.width=I.displayWidth,l.height=I.displayHeight):(l.width=I.width,l.height=I.height),l}this.allocateTextureUnit=dt,this.resetTextureUnits=z,this.getTextureUnits=Y,this.setTextureUnits=j,this.setTexture2D=W,this.setTexture2DArray=q,this.setTexture3D=et,this.setTextureCube=nt,this.rebindTextures=Se,this.setupRenderTarget=Me,this.updateRenderTargetMipmap=D,this.updateMultisampleRenderTarget=Jt,this.setupDepthRenderbuffer=be,this.setupFrameBufferTexture=Ht,this.useMultisampledRTT=st,this.dispose=R}function Q0(i,t){function e(n,s=hi){let r,a=ve.getTransfer(s);if(n===un)return i.UNSIGNED_BYTE;if(n===Ua)return i.UNSIGNED_SHORT_4_4_4_4;if(n===Fa)return i.UNSIGNED_SHORT_5_5_5_1;if(n===Ic)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===Pc)return i.UNSIGNED_INT_10F_11F_11F_REV;if(n===Cc)return i.BYTE;if(n===Rc)return i.SHORT;if(n===bs)return i.UNSIGNED_SHORT;if(n===Na)return i.INT;if(n===Bn)return i.UNSIGNED_INT;if(n===An)return i.FLOAT;if(n===zn)return i.HALF_FLOAT;if(n===Lc)return i.ALPHA;if(n===Dc)return i.RGB;if(n===Gn)return i.RGBA;if(n===Xn)return i.DEPTH_COMPONENT;if(n===$n)return i.DEPTH_STENCIL;if(n===Nc)return i.RED;if(n===Oa)return i.RED_INTEGER;if(n===Ei)return i.RG;if(n===Ba)return i.RG_INTEGER;if(n===za)return i.RGBA_INTEGER;if(n===sr||n===rr||n===ar||n===or)if(a===we)if(r=t.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===sr)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===rr)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===ar)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===or)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=t.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===sr)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===rr)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===ar)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===or)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===Ga||n===ka||n===Va||n===Ha)if(r=t.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===Ga)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===ka)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===Va)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===Ha)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===Wa||n===qa||n===Xa||n===Ya||n===Za||n===cr||n===Ja)if(r=t.get("WEBGL_compressed_texture_etc"),r!==null){if(n===Wa||n===qa)return a===we?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===Xa)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===Ya)return r.COMPRESSED_R11_EAC;if(n===Za)return r.COMPRESSED_SIGNED_R11_EAC;if(n===cr)return r.COMPRESSED_RG11_EAC;if(n===Ja)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===$a||n===Ka||n===Qa||n===ja||n===to||n===eo||n===no||n===io||n===so||n===ro||n===ao||n===oo||n===co||n===lo)if(r=t.get("WEBGL_compressed_texture_astc"),r!==null){if(n===$a)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===Ka)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===Qa)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===ja)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===to)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===eo)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===no)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===io)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===so)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===ro)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===ao)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===oo)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===co)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===lo)return a===we?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===ho||n===uo||n===fo)if(r=t.get("EXT_texture_compression_bptc"),r!==null){if(n===ho)return a===we?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===uo)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===fo)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===po||n===mo||n===lr||n===go)if(r=t.get("EXT_texture_compression_rgtc"),r!==null){if(n===po)return r.COMPRESSED_RED_RGTC1_EXT;if(n===mo)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===lr)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===go)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===Hi?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:e}}var j0=`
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

}`,tl=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(t,e){if(this.texture===null){let n=new Zs(t.texture);(t.depthNear!==e.depthNear||t.depthFar!==e.depthFar)&&(this.depthNear=t.depthNear,this.depthFar=t.depthFar),this.texture=n}}getMesh(t){if(this.texture!==null&&this.mesh===null){let e=t.cameras[0].viewport,n=new Zn({vertexShader:j0,fragmentShader:tg,uniforms:{depthColor:{value:this.texture},depthWidth:{value:e.z},depthHeight:{value:e.w}}});this.mesh=new ne(new Js(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},el=class extends Yn{constructor(t,e){super();let n=this,s=null,r=1,a=null,o="local-floor",c=1,l=null,h=null,d=null,u=null,m=null,g=null,x=typeof XRWebGLBinding<"u",p=new tl,f={},M=e.getContextAttributes(),A=null,y=null,C=[],T=[],_=new fe,E=null,V=null,B=new sn;B.viewport=new Re;let F=new sn;F.viewport=new Re;let P=[B,F],S=new La,w=null,R=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(U){let W=C[U];return W===void 0&&(W=new ms,C[U]=W),W.getTargetRaySpace()},this.getControllerGrip=function(U){let W=C[U];return W===void 0&&(W=new ms,C[U]=W),W.getGripSpace()},this.getHand=function(U){let W=C[U];return W===void 0&&(W=new ms,C[U]=W),W.getHandSpace()};function L(U){let W=T.indexOf(U.inputSource);if(W===-1)return;let q=C[W];q!==void 0&&(q.update(U.inputSource,U.frame,l||a),q.dispatchEvent({type:U.type,data:U.inputSource}))}function O(){s.removeEventListener("select",L),s.removeEventListener("selectstart",L),s.removeEventListener("selectend",L),s.removeEventListener("squeeze",L),s.removeEventListener("squeezestart",L),s.removeEventListener("squeezeend",L),s.removeEventListener("end",O),s.removeEventListener("inputsourceschange",k);for(let U=0;U<C.length;U++){let W=T[U];W!==null&&(T[U]=null,C[U].disconnect(W))}w=null,R=null,p.reset();for(let U in f)delete f[U];if(t.setRenderTarget(A),m=null,u=null,d=null,s=null,y=null,dt.stop(),n.isPresenting=!1,t.setPixelRatio(E),t.setSize(_.width,_.height,!1),V!==null){let U=V.camera;U.fov=V.fov,U.zoom=V.zoom,U.updateProjectionMatrix(),V=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(U){r=U,n.isPresenting===!0&&ee("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(U){o=U,n.isPresenting===!0&&ee("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return l||a},this.setReferenceSpace=function(U){l=U},this.getBaseLayer=function(){return u!==null?u:m},this.getBinding=function(){return d===null&&x&&(d=new XRWebGLBinding(s,e)),d},this.getFrame=function(){return g},this.getSession=function(){return s},this.setSession=async function(U){if(s=U,s!==null){if(A=t.getRenderTarget(),s.addEventListener("select",L),s.addEventListener("selectstart",L),s.addEventListener("selectend",L),s.addEventListener("squeeze",L),s.addEventListener("squeezestart",L),s.addEventListener("squeezeend",L),s.addEventListener("end",O),s.addEventListener("inputsourceschange",k),M.xrCompatible!==!0&&await e.makeXRCompatible(),E=t.getPixelRatio(),t.getSize(_),x&&"createProjectionLayer"in XRWebGLBinding.prototype){let q=null,et=null,nt=null;M.depth&&(nt=M.stencil?e.DEPTH24_STENCIL8:e.DEPTH_COMPONENT24,q=M.stencil?$n:Xn,et=M.stencil?Hi:Bn);let ot={colorFormat:e.RGBA8,depthFormat:nt,scaleFactor:r};d=this.getBinding(),u=d.createProjectionLayer(ot),s.updateRenderState({layers:[u]}),t.setPixelRatio(1),t.setSize(u.textureWidth,u.textureHeight,!1),y=new _n(u.textureWidth,u.textureHeight,{format:Gn,type:un,depthTexture:new ai(u.textureWidth,u.textureHeight,et,void 0,void 0,void 0,void 0,void 0,void 0,q),stencilBuffer:M.stencil,colorSpace:t.outputColorSpace,samples:M.antialias?4:0,resolveDepthBuffer:u.ignoreDepthValues===!1,resolveStencilBuffer:u.ignoreDepthValues===!1,storeMultisampledDepthBuffer:u.ignoreDepthValues===!1,storeMultisampledStencilBuffer:u.ignoreDepthValues===!1})}else{let q={antialias:M.antialias,alpha:!0,depth:M.depth,stencil:M.stencil,framebufferScaleFactor:r};m=new XRWebGLLayer(s,e,q),s.updateRenderState({baseLayer:m}),t.setPixelRatio(1),t.setSize(m.framebufferWidth,m.framebufferHeight,!1),y=new _n(m.framebufferWidth,m.framebufferHeight,{format:Gn,type:un,colorSpace:t.outputColorSpace,stencilBuffer:M.stencil,resolveDepthBuffer:m.ignoreDepthValues===!1,resolveStencilBuffer:m.ignoreDepthValues===!1,storeMultisampledDepthBuffer:m.ignoreDepthValues===!1,storeMultisampledStencilBuffer:m.ignoreDepthValues===!1})}y.isXRRenderTarget=!0,this.setFoveation(c),l=null,a=await s.requestReferenceSpace(o),dt.setContext(s),dt.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(s!==null)return s.environmentBlendMode},this.getDepthTexture=function(){return p.getDepthTexture()};function k(U){for(let W=0;W<U.removed.length;W++){let q=U.removed[W],et=T.indexOf(q);et>=0&&(T[et]=null,C[et].disconnect(q))}for(let W=0;W<U.added.length;W++){let q=U.added[W],et=T.indexOf(q);if(et===-1){for(let ot=0;ot<C.length;ot++)if(ot>=T.length){T.push(q),et=ot;break}else if(T[ot]===null){T[ot]=q,et=ot;break}if(et===-1)break}let nt=C[et];nt&&nt.connect(q)}}function N(U,W){W===null?U.matrixWorld.copy(U.matrix):U.matrixWorld.multiplyMatrices(W.matrixWorld,U.matrix),U.matrixWorldInverse.copy(U.matrixWorld).invert()}this.updateCamera=function(U){if(s===null)return;let W=U.near,q=U.far;p.texture!==null&&(p.depthNear>0&&(W=p.depthNear),p.depthFar>0&&(q=p.depthFar)),S.near=F.near=B.near=W,S.far=F.far=B.far=q,(w!==S.near||R!==S.far)&&(s.updateRenderState({depthNear:S.near,depthFar:S.far}),w=S.near,R=S.far),S.layers.mask=U.layers.mask|6,B.layers.mask=S.layers.mask&-5,F.layers.mask=S.layers.mask&-3;let et=U.parent,nt=S.cameras;N(S,et);for(let ot=0;ot<nt.length;ot++)N(nt[ot],et);S.projectionMatrix.copy(B.projectionMatrix),S.projectionMatrixInverse.copy(B.projectionMatrixInverse),V===null&&U.isPerspectiveCamera&&(V={camera:U,fov:U.fov,zoom:U.zoom}),z(U,S,et)};function z(U,W,q){q===null?U.matrix.copy(W.matrixWorld):(U.matrix.copy(q.matrixWorld),U.matrix.invert(),U.matrix.multiply(W.matrixWorld)),U.matrix.decompose(U.position,U.quaternion,U.scale),U.updateMatrixWorld(!0),U.projectionMatrix.copy(W.projectionMatrix),U.projectionMatrixInverse.copy(W.projectionMatrixInverse),U.isPerspectiveCamera&&(U.fov=ua*2*Math.atan(1/U.projectionMatrix.elements[5]),U.zoom=1)}this.getCamera=function(){return S},this.getFoveation=function(){if(!(u===null&&m===null))return c},this.setFoveation=function(U){c=U,u!==null&&(u.fixedFoveation=U),m!==null&&m.fixedFoveation!==void 0&&(m.fixedFoveation=U)},this.hasDepthSensing=function(){return p.texture!==null},this.getDepthSensingMesh=function(){return p.getMesh(S)},this.getCameraTexture=function(U){return f[U]};let Y=null;function j(U,W){if(h=W.getViewerPose(l||a),g=W,h!==null){let q=h.views;m!==null&&(t.setRenderTargetFramebuffer(y,m.framebuffer),t.setRenderTarget(y));let et=!1;q.length!==S.cameras.length&&(S.cameras.length=0,et=!0);for(let ht=0;ht<q.length;ht++){let gt=q[ht],vt=null;if(m!==null)vt=m.getViewport(gt);else{let Xt=d.getViewSubImage(u,gt);vt=Xt.viewport,ht===0&&(t.setRenderTargetTextures(y,Xt.colorTexture,Xt.depthStencilTexture),t.setRenderTarget(y))}let St=P[ht];St===void 0&&(St=new sn,St.layers.enable(ht),St.viewport=new Re,P[ht]=St),St.matrix.fromArray(gt.transform.matrix),St.matrix.decompose(St.position,St.quaternion,St.scale),St.projectionMatrix.fromArray(gt.projectionMatrix),St.projectionMatrixInverse.copy(St.projectionMatrix).invert(),St.viewport.set(vt.x,vt.y,vt.width,vt.height),ht===0&&(S.matrix.copy(St.matrix),S.matrix.decompose(S.position,S.quaternion,S.scale)),et===!0&&S.cameras.push(St)}let nt=s.enabledFeatures;if(nt&&nt.includes("depth-sensing")&&s.depthUsage=="gpu-optimized"&&x){d=n.getBinding();let ht=d.getDepthInformation(q[0]);ht&&ht.isValid&&ht.texture&&p.init(ht,s.renderState)}if(nt&&nt.includes("camera-access")&&x){t.state.unbindTexture(),d=n.getBinding();for(let ht=0;ht<q.length;ht++){let gt=q[ht].camera;if(gt){let vt=f[gt];vt||(vt=new Zs,f[gt]=vt);let St=d.getCameraImage(gt);vt.sourceTexture=St}}}}for(let q=0;q<C.length;q++){let et=T[q],nt=C[q];et!==null&&nt!==void 0&&nt.update(et,W,l||a)}Y&&Y(U,W),W.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:W}),g=null}let dt=new nu;dt.setAnimationLoop(j),this.setAnimationLoop=function(U){Y=U},this.dispose=function(){}}},eg=new Ce,fu=new ie;fu.set(-1,0,0,0,1,0,0,0,1);function ng(i,t){function e(p,f){p.matrixAutoUpdate===!0&&p.updateMatrix(),f.value.copy(p.matrix)}function n(p,f){f.color.getRGB(p.fogColor.value,kc(i)),f.isFog?(p.fogNear.value=f.near,p.fogFar.value=f.far):f.isFogExp2&&(p.fogDensity.value=f.density)}function s(p,f,M,A,y){f.isNodeMaterial?f.uniformsNeedUpdate=!1:f.isMeshBasicMaterial?r(p,f):f.isMeshLambertMaterial?(r(p,f),f.envMap&&(p.envMapIntensity.value=f.envMapIntensity)):f.isMeshToonMaterial?(r(p,f),d(p,f)):f.isMeshPhongMaterial?(r(p,f),h(p,f),f.envMap&&(p.envMapIntensity.value=f.envMapIntensity)):f.isMeshStandardMaterial?(r(p,f),u(p,f),f.isMeshPhysicalMaterial&&m(p,f,y)):f.isMeshMatcapMaterial?(r(p,f),g(p,f)):f.isMeshDepthMaterial?r(p,f):f.isMeshDistanceMaterial?(r(p,f),x(p,f)):f.isMeshNormalMaterial?r(p,f):f.isLineBasicMaterial?(a(p,f),f.isLineDashedMaterial&&o(p,f)):f.isPointsMaterial?c(p,f,M,A):f.isSpriteMaterial?l(p,f):f.isShadowMaterial?(p.color.value.copy(f.color),p.opacity.value=f.opacity):f.isShaderMaterial&&(f.uniformsNeedUpdate=!1)}function r(p,f){p.opacity.value=f.opacity,f.color&&p.diffuse.value.copy(f.color),f.emissive&&p.emissive.value.copy(f.emissive).multiplyScalar(f.emissiveIntensity),f.map&&(p.map.value=f.map,e(f.map,p.mapTransform)),f.alphaMap&&(p.alphaMap.value=f.alphaMap,e(f.alphaMap,p.alphaMapTransform)),f.bumpMap&&(p.bumpMap.value=f.bumpMap,e(f.bumpMap,p.bumpMapTransform),p.bumpScale.value=f.bumpScale,f.side===Je&&(p.bumpScale.value*=-1)),f.normalMap&&(p.normalMap.value=f.normalMap,e(f.normalMap,p.normalMapTransform),p.normalScale.value.copy(f.normalScale),f.side===Je&&p.normalScale.value.negate()),f.displacementMap&&(p.displacementMap.value=f.displacementMap,e(f.displacementMap,p.displacementMapTransform),p.displacementScale.value=f.displacementScale,p.displacementBias.value=f.displacementBias),f.emissiveMap&&(p.emissiveMap.value=f.emissiveMap,e(f.emissiveMap,p.emissiveMapTransform)),f.specularMap&&(p.specularMap.value=f.specularMap,e(f.specularMap,p.specularMapTransform)),f.alphaTest>0&&(p.alphaTest.value=f.alphaTest);let M=t.get(f),A=M.envMap,y=M.envMapRotation;A&&(p.envMap.value=A,p.envMapRotation.value.setFromMatrix4(eg.makeRotationFromEuler(y)).transpose(),A.isCubeTexture&&A.isRenderTargetTexture===!1&&p.envMapRotation.value.premultiply(fu),p.reflectivity.value=f.reflectivity,p.ior.value=f.ior,p.refractionRatio.value=f.refractionRatio),f.lightMap&&(p.lightMap.value=f.lightMap,p.lightMapIntensity.value=f.lightMapIntensity,e(f.lightMap,p.lightMapTransform)),f.aoMap&&(p.aoMap.value=f.aoMap,p.aoMapIntensity.value=f.aoMapIntensity,e(f.aoMap,p.aoMapTransform))}function a(p,f){p.diffuse.value.copy(f.color),p.opacity.value=f.opacity,f.map&&(p.map.value=f.map,e(f.map,p.mapTransform))}function o(p,f){p.dashSize.value=f.dashSize,p.totalSize.value=f.dashSize+f.gapSize,p.scale.value=f.scale}function c(p,f,M,A){p.diffuse.value.copy(f.color),p.opacity.value=f.opacity,p.size.value=f.size*M,p.scale.value=A*.5,f.map&&(p.map.value=f.map,e(f.map,p.uvTransform)),f.alphaMap&&(p.alphaMap.value=f.alphaMap,e(f.alphaMap,p.alphaMapTransform)),f.alphaTest>0&&(p.alphaTest.value=f.alphaTest)}function l(p,f){p.diffuse.value.copy(f.color),p.opacity.value=f.opacity,p.rotation.value=f.rotation,f.map&&(p.map.value=f.map,e(f.map,p.mapTransform)),f.alphaMap&&(p.alphaMap.value=f.alphaMap,e(f.alphaMap,p.alphaMapTransform)),f.alphaTest>0&&(p.alphaTest.value=f.alphaTest)}function h(p,f){p.specular.value.copy(f.specular),p.shininess.value=Math.max(f.shininess,1e-4)}function d(p,f){f.gradientMap&&(p.gradientMap.value=f.gradientMap)}function u(p,f){p.metalness.value=f.metalness,f.metalnessMap&&(p.metalnessMap.value=f.metalnessMap,e(f.metalnessMap,p.metalnessMapTransform)),p.roughness.value=f.roughness,f.roughnessMap&&(p.roughnessMap.value=f.roughnessMap,e(f.roughnessMap,p.roughnessMapTransform)),f.envMap&&(p.envMapIntensity.value=f.envMapIntensity)}function m(p,f,M){p.ior.value=f.ior,f.diffuseRoughness>0&&(p.diffuseRoughness.value=f.diffuseRoughness,f.diffuseRoughnessMap&&(p.diffuseRoughnessMap.value=f.diffuseRoughnessMap,e(f.diffuseRoughnessMap,p.diffuseRoughnessMapTransform))),f.sheen>0&&(p.sheenColor.value.copy(f.sheenColor).multiplyScalar(f.sheen),p.sheenRoughness.value=f.sheenRoughness,f.sheenColorMap&&(p.sheenColorMap.value=f.sheenColorMap,e(f.sheenColorMap,p.sheenColorMapTransform)),f.sheenRoughnessMap&&(p.sheenRoughnessMap.value=f.sheenRoughnessMap,e(f.sheenRoughnessMap,p.sheenRoughnessMapTransform))),f.clearcoat>0&&(p.clearcoat.value=f.clearcoat,p.clearcoatRoughness.value=f.clearcoatRoughness,f.clearcoatMap&&(p.clearcoatMap.value=f.clearcoatMap,e(f.clearcoatMap,p.clearcoatMapTransform)),f.clearcoatRoughnessMap&&(p.clearcoatRoughnessMap.value=f.clearcoatRoughnessMap,e(f.clearcoatRoughnessMap,p.clearcoatRoughnessMapTransform)),f.clearcoatNormalMap&&(p.clearcoatNormalMap.value=f.clearcoatNormalMap,e(f.clearcoatNormalMap,p.clearcoatNormalMapTransform),p.clearcoatNormalScale.value.copy(f.clearcoatNormalScale),f.side===Je&&p.clearcoatNormalScale.value.negate())),f.dispersion>0&&(p.dispersion.value=f.dispersion),f.retroreflectivity>0&&(p.retroreflectivity.value=f.retroreflectivity),f.iridescence>0&&(p.iridescence.value=f.iridescence,p.iridescenceIOR.value=f.iridescenceIOR,p.iridescenceThicknessMinimum.value=f.iridescenceThicknessMinimum,p.iridescenceThicknessMaximum.value=f.iridescenceThicknessMaximum,f.iridescenceMap&&(p.iridescenceMap.value=f.iridescenceMap,e(f.iridescenceMap,p.iridescenceMapTransform)),f.iridescenceThicknessMap&&(p.iridescenceThicknessMap.value=f.iridescenceThicknessMap,e(f.iridescenceThicknessMap,p.iridescenceThicknessMapTransform))),f.transmission>0&&(p.transmission.value=f.transmission,p.transmissionSamplerMap.value=M.texture,p.transmissionSamplerSize.value.set(M.width,M.height),f.transmissionMap&&(p.transmissionMap.value=f.transmissionMap,e(f.transmissionMap,p.transmissionMapTransform)),p.thickness.value=f.thickness,f.thicknessMap&&(p.thicknessMap.value=f.thicknessMap,e(f.thicknessMap,p.thicknessMapTransform)),p.attenuationDistance.value=f.attenuationDistance,p.attenuationColor.value.copy(f.attenuationColor)),f.anisotropy>0&&(p.anisotropyVector.value.set(f.anisotropy*Math.cos(f.anisotropyRotation),f.anisotropy*Math.sin(f.anisotropyRotation)),f.anisotropyMap&&(p.anisotropyMap.value=f.anisotropyMap,e(f.anisotropyMap,p.anisotropyMapTransform))),p.specularIntensity.value=f.specularIntensity,p.specularColor.value.copy(f.specularColor),f.specularColorMap&&(p.specularColorMap.value=f.specularColorMap,e(f.specularColorMap,p.specularColorMapTransform)),f.specularIntensityMap&&(p.specularIntensityMap.value=f.specularIntensityMap,e(f.specularIntensityMap,p.specularIntensityMapTransform))}function g(p,f){f.matcap&&(p.matcap.value=f.matcap)}function x(p,f){let M=t.get(f).light;p.referencePosition.value.setFromMatrixPosition(M.matrixWorld),p.nearDistance.value=M.shadow.camera.near,p.farDistance.value=M.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:s}}function ig(i,t,e,n){let s={},r={};function a(M,A){let y=A.program;n.uniformBlockBinding(M,y,s[M.id])}function o(M,A){let y=s[M.id];y===void 0&&(g(M),y=c(M),s[M.id]=y,M.addEventListener("dispose",p));let C=A.program;n.updateUBOMapping(M,C);let T=t.render.frame;r[M.id]!==T&&(l(M),r[M.id]=T)}function c(M){let A=i.createBuffer(),y=M.__size,C=M.usage;return i.bindBuffer(i.UNIFORM_BUFFER,A),i.bufferData(i.UNIFORM_BUFFER,y,C),i.bindBuffer(i.UNIFORM_BUFFER,null),A}function l(M){let A=s[M.id],y=M.uniforms,C=M.__cache;i.bindBuffer(i.UNIFORM_BUFFER,A);for(let T=0,_=y.length;T<_;T++){let E=y[T];if(Array.isArray(E))for(let V=0,B=E.length;V<B;V++)h(E[V],T,V,C);else h(E,T,0,C)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function h(M,A,y,C){if(u(M,A,y,C)===!0){let T=M.__offset,_=M.value;if(Array.isArray(_)){let E=0;for(let V=0;V<_.length;V++){let B=_[V],F=x(B,!0);d(B,M.__data,E),E+=F.storage/Float32Array.BYTES_PER_ELEMENT}}else d(_,M.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,T,M.__data)}}function d(M,A,y){typeof M=="number"||typeof M=="boolean"?A[y]=M:M.isMatrix3?(A[y]=M.elements[0],A[y+1]=M.elements[1],A[y+2]=M.elements[2],A[y+3]=0,A[y+4]=M.elements[3],A[y+5]=M.elements[4],A[y+6]=M.elements[5],A[y+7]=0,A[y+8]=M.elements[6],A[y+9]=M.elements[7],A[y+10]=M.elements[8],A[y+11]=0):ArrayBuffer.isView(M)?A.set(M.subarray(0,A.length-y),y):M.toArray(A,y)}function u(M,A,y,C){let T=M.value,_=A+"_"+y;if(Array.isArray(T)){C[_]===void 0&&(C[_]=[]);let E=C[_],V=!1;for(let B=0;B<T.length;B++)m(T[B],E,B)===!0&&(V=!0);return V}return m(T,C,_)}function m(M,A,y){if(A[y]===void 0)return typeof M=="number"||typeof M=="boolean"?A[y]=M:ArrayBuffer.isView(M)?A[y]=M.slice():A[y]=M.clone(),!0;{let C=A[y];if(typeof M=="number"||typeof M=="boolean"){if(C!==M)return A[y]=M,!0}else{if(ArrayBuffer.isView(M))return!0;if(C.equals(M)===!1)return C.copy(M),!0}}return!1}function g(M){let A=M.uniforms,y=0,C=16;for(let _=0,E=A.length;_<E;_++){let V=Array.isArray(A[_])?A[_]:[A[_]];for(let B=0,F=V.length;B<F;B++){let P=V[B],S=Array.isArray(P.value)?P.value:[P.value],w=Array.isArray(A[_])||Array.isArray(P.value),R=y;for(let O=0,k=S.length;O<k;O++){let N=S[O],z=x(N,w),Y=y%C,j=Y%z.boundary,dt=Y+j;y+=j,dt!==0&&C-dt<z.storage&&(y+=C-dt),O===0&&(R=y),y+=z.storage}let L=P.type==="int"?Int32Array:P.type==="uint"?Uint32Array:Float32Array;P.__data=new L((y-R)/Float32Array.BYTES_PER_ELEMENT),P.__offset=R}}let T=y%C;return T>0&&(y+=C-T),M.__size=y,M.__cache={},this}function x(M,A){let y={boundary:0,storage:0};return typeof M=="number"||typeof M=="boolean"?(y.boundary=4,y.storage=4):M.isVector2?(y.boundary=8,y.storage=8):M.isVector3||M.isColor?(y.boundary=16,y.storage=12):M.isVector4?(y.boundary=16,y.storage=16):M.isMatrix3?(y.boundary=16,y.storage=48):M.isMatrix4?(y.boundary=16,y.storage=64):M.isTexture?ee("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(M)?(y.boundary=16,y.storage=M.byteLength):ee("WebGLRenderer: Unsupported uniform value type.",M),A===!0&&(y.boundary=16,y.storage=Math.ceil(y.storage/16)*16),y}function p(M){let A=M.target;A.removeEventListener("dispose",p),i.deleteBuffer(s[A.id]),delete s[A.id],delete r[A.id]}function f(){for(let M in s)i.deleteBuffer(s[M]);s={},r={}}return{bind:a,update:o,dispose:f}}var sg=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),Kn=null;function rg(){return Kn===null&&(Kn=new yi(sg,16,16,Ei,zn),Kn.name="DFG_LUT",Kn.minFilter=Ve,Kn.magFilter=Ve,Kn.wrapS=bn,Kn.wrapT=bn,Kn.generateMipmaps=!1,Kn.needsUpdate=!0),Kn}var To=class{constructor(t={}){let{canvas:e=Eh(),context:n=null,depth:s=!0,stencil:r=!1,alpha:a=!1,antialias:o=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:l=!1,powerPreference:h="default",failIfMajorPerformanceCaveat:d=!1,reversedDepthBuffer:u=!1,outputBufferType:m=un}=t;this.isWebGLRenderer=!0;let g;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");g=n.getContextAttributes().alpha}else g=a;let x=m,p=new Set([za,Ba,Oa]),f=new Set([un,Bn,bs,Hi,Ua,Fa]),M=new Uint32Array(4),A=new Int32Array(4),y={textures:[],min:[],max:[],resolution:[],intensity:[]},C=null,T=null,_=[],E=[],V=null;this.domElement=e,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=Jn,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let B=this,F=!1,P=null,S=null,w=null,R=null;this._outputColorSpace=gn;let L=0,O=0,k=null,N=-1,z=null,Y=new Re,j=new Re,dt=null,U=new se(0),W=0,q=e.width,et=e.height,nt=1,ot=null,ct=null,ht=new Re(0,0,q,et),gt=new Re(0,0,q,et),vt=!1,St=new bi,Xt=new ga,Tt=!1,Ut=!1,Ht=new Ce,ue=new J,Kt=new Re,be={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},Se=!1;function Me(){return k===null?nt:1}let D=n;function Wt(b,H){return e.getContext(b,H)}let Jt,pt,st,kt,Rt,Ot,I,v,X,ut,at,yt,mt,K,it,Mt,bt,G,Q,rt,_t,wt,At;try{let b={alpha:!0,depth:s,stencil:r,antialias:o,premultipliedAlpha:c,preserveDrawingBuffer:l,powerPreference:h,failIfMajorPerformanceCaveat:d};if("setAttribute"in e&&e.setAttribute("data-engine",`three.js r${"188"}`),e.addEventListener("webglcontextlost",jt,!1),e.addEventListener("webglcontextrestored",Bt,!1),e.addEventListener("webglcontextcreationerror",It,!1),D===null){let H="webgl2";if(D=Wt(H,b),D===null)throw Wt(H)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Yt()}catch(b){throw e.removeEventListener("webglcontextlost",jt,!1),e.removeEventListener("webglcontextrestored",Bt,!1),e.removeEventListener("webglcontextcreationerror",It,!1),Qt("WebGLRenderer: "+b.message),b}function Yt(){Jt=new gm(D),Jt.init(),_t=new Q0(D,Jt),pt=new rm(D,Jt,t,_t),st=new $0(D,Jt),pt.reversedDepthBuffer&&u&&st.buffers.depth.setReversed(!0),S=D.createFramebuffer(),w=D.createFramebuffer(),R=D.createFramebuffer(),kt=new vm(D),Rt=new F0,Ot=new K0(D,Jt,st,Rt,pt,_t,kt),I=new mm(B),v=new xf(D),wt=new im(D,v),X=new _m(D,v,kt,wt),ut=new ym(D,X,v,wt,kt),G=new Mm(D,pt,Ot),it=new am(Rt),at=new U0(B,I,Jt,pt,wt,it),yt=new ng(B,Rt),mt=new B0,K=new W0(Jt),bt=new nm(B,I,st,ut,g,c),Mt=new J0(B,ut,pt),At=new ig(D,kt,pt,st),Q=new sm(D,Jt,kt),rt=new xm(D,Jt,kt),kt.programs=at.programs,B.capabilities=pt,B.extensions=Jt,B.properties=Rt,B.renderLists=mt,B.shadowMap=Mt,B.state=st,B.info=kt}x!==un&&(V=new Sm(x,e.width,e.height,o,s,r));let lt=new el(B,D);this.xr=lt,this.getContext=function(){return D},this.getContextAttributes=function(){return D.getContextAttributes()},this.forceContextLoss=function(){let b=Jt.get("WEBGL_lose_context");b&&b.loseContext()},this.forceContextRestore=function(){let b=Jt.get("WEBGL_lose_context");b&&b.restoreContext()},this.getPixelRatio=function(){return nt},this.setPixelRatio=function(b){b===void 0||b===nt||(nt=b,this.setSize(q,et,!1))},this.getSize=function(b){return b.set(q,et)},this.setSize=function(b,H,tt=!0){if(lt.isPresenting){ee("WebGLRenderer: Can't change size while VR device is presenting.");return}q=b,et=H,e.width=Math.floor(b*nt),e.height=Math.floor(H*nt),tt===!0&&(e.style.width=b+"px",e.style.height=H+"px"),V!==null&&V.setSize(e.width,e.height),this.setViewport(0,0,b,H)},this.getDrawingBufferSize=function(b){return b.set(q*nt,et*nt).floor()},this.setDrawingBufferSize=function(b,H,tt){q=b,et=H,nt=tt,e.width=Math.floor(b*tt),e.height=Math.floor(H*tt),V!==null&&V.setSize(e.width,e.height),this.setViewport(0,0,b,H)},this.setEffects=function(b){if(x===un){Qt("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(b){for(let H=0;H<b.length;H++)if(b[H].isOutputPass===!0){ee("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}V.setEffects(b||[])},this.getCurrentViewport=function(b){return b.copy(Y)},this.getViewport=function(b){return b.copy(ht)},this.setViewport=function(b,H,tt,Z){b.isVector4?ht.set(b.x,b.y,b.z,b.w):ht.set(b,H,tt,Z),st.viewport(Y.copy(ht).multiplyScalar(Me()).round())},this.getScissor=function(b){return b.copy(gt)},this.setScissor=function(b,H,tt,Z){b.isVector4?gt.set(b.x,b.y,b.z,b.w):gt.set(b,H,tt,Z),st.scissor(j.copy(gt).multiplyScalar(Me()).round())},this.getScissorTest=function(){return vt},this.setScissorTest=function(b){st.setScissorTest(vt=b)},this.setOpaqueSort=function(b){ot=b},this.setTransparentSort=function(b){ct=b},this.getClearColor=function(b){return b.copy(bt.getClearColor())},this.setClearColor=function(){bt.setClearColor(...arguments)},this.getClearAlpha=function(){return bt.getClearAlpha()},this.setClearAlpha=function(){bt.setClearAlpha(...arguments)},this.clear=function(b=!0,H=!0,tt=!0){let Z=0;if(b){let $=!1;if(k!==null){let Et=k.texture.format;$=p.has(Et)}if($){let Et=k.texture.type,zt=f.has(Et),Ct=bt.getClearColor(),Nt=bt.getClearAlpha(),Zt=Ct.r,te=Ct.g,xe=Ct.b;zt?(M[0]=Zt,M[1]=te,M[2]=xe,M[3]=Nt,D.clearBufferuiv(D.COLOR,0,M)):(A[0]=Zt,A[1]=te,A[2]=xe,A[3]=Nt,D.clearBufferiv(D.COLOR,0,A))}else Z|=D.COLOR_BUFFER_BIT}H&&(Z|=D.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),tt&&(Z|=D.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),Z!==0&&D.clear(Z)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(b){b.setRenderer(this),P=b},this.dispose=function(){e.removeEventListener("webglcontextlost",jt,!1),e.removeEventListener("webglcontextrestored",Bt,!1),e.removeEventListener("webglcontextcreationerror",It,!1),V!==null&&V.dispose(),bt.dispose(),mt.dispose(),K.dispose(),Ot.dispose(),Rt.dispose(),I.dispose(),ut.dispose(),X.dispose(),wt.dispose(),At.dispose(),at.dispose(),lt.dispose(),lt.removeEventListener("sessionstart",fl),lt.removeEventListener("sessionend",dl),Ii.stop()};function jt(b){b.preventDefault(),zc("WebGLRenderer: Context Lost."),F=!0}function Bt(){zc("WebGLRenderer: Context Restored."),F=!1;let b=kt.autoReset,H=Mt.enabled,tt=Mt.autoUpdate,Z=Mt.needsUpdate,$=Mt.type;Yt(),kt.autoReset=b,Mt.enabled=H,Mt.autoUpdate=tt,Mt.needsUpdate=Z,Mt.type=$}function It(b){Qt("WebGLRenderer: A WebGL context could not be created. Reason: ",b.statusMessage)}function ce(b){let H=b.target;H.removeEventListener("dispose",ce),ze(H)}function ze(b){Rn(b),Rt.remove(b)}function Rn(b){let H=Rt.get(b).programs;H!==void 0&&(H.forEach(function(tt){at.releaseProgram(tt)}),(b.isShaderMaterial||b.isNodeMaterial)&&at.releaseShaderCache(b))}this.renderBufferDirect=function(b,H,tt,Z,$,Et){H===null&&(H=be);let zt=$.isMesh&&$.matrixWorld.determinantAffine()<0,Ct=Au(b,H,tt,Z,$);st.setMaterial(Z,zt);let Nt=tt.index,Zt=1;if(Z.wireframe===!0){if(Nt=X.getWireframeAttribute(tt),Nt===void 0)return;Zt=2}let te=tt.drawRange,xe=tt.attributes.position,Vt=te.start*Zt,pe=(te.start+te.count)*Zt;Et!==null&&(Vt=Math.max(Vt,Et.start*Zt),pe=Math.min(pe,(Et.start+Et.count)*Zt)),Nt!==null?(Vt=Math.max(Vt,0),pe=Math.min(pe,Nt.count)):xe!=null&&(Vt=Math.max(Vt,0),pe=Math.min(pe,xe.count));let Oe=pe-Vt;if(Oe<0||Oe===1/0)return;wt.setup($,Z,Ct,tt,Nt);let Ee,Ae=Q;if(Nt!==null&&(Ee=v.get(Nt),Ae=rt,Ae.setIndex(Ee)),$.isMesh)Z.wireframe===!0?(st.setLineWidth(Z.wireframeLinewidth*Me()),Ae.setMode(D.LINES)):Ae.setMode(D.TRIANGLES);else if($.isLine){let $e=Z.linewidth;$e===void 0&&($e=1),st.setLineWidth($e*Me()),$.isLineSegments?Ae.setMode(D.LINES):$.isLineLoop?Ae.setMode(D.LINE_LOOP):Ae.setMode(D.LINE_STRIP)}else $.isPoints?Ae.setMode(D.POINTS):$.isSprite&&Ae.setMode(D.TRIANGLES);if($.isBatchedMesh)if(Jt.get("WEBGL_multi_draw"))Ae.renderMultiDraw($._multiDrawStarts,$._multiDrawCounts,$._multiDrawCount);else{let $e=$._multiDrawStarts,Gt=$._multiDrawCounts,nn=$._multiDrawCount,Te=Nt?v.get(Nt).bytesPerElement:1,Pi=Rt.get(Z).currentProgram.getUniforms();for(let Ke=0;Ke<nn;Ke++)Pi.setValue(D,"_gl_DrawID",Ke),Ae.render($e[Ke]/Te,Gt[Ke])}else if($.isInstancedMesh)Ae.renderInstances(Vt,Oe,$.count);else if(tt.isInstancedBufferGeometry){let $e=tt._maxInstanceCount!==void 0?tt._maxInstanceCount:1/0,Gt=Math.min(tt.instanceCount,$e);Ae.renderInstances(Vt,Oe,Gt)}else Ae.render(Vt,Oe)};function ul(b,H,tt,Z){P!==null&&b.isNodeMaterial&&P.setObject(Z,b),Tt===!0&&it.setState(b,tt,!1),b.transparent===!0&&b.side===hn&&b.forceSinglePass===!1?(b.side=Je,b.needsUpdate=!0,Ls(b,H,Z),b.side=On,b.needsUpdate=!0,Ls(b,H,Z),b.side=hn):Ls(b,H,Z)}this.compile=function(b,H,tt=null){tt===null&&(tt=b),P!==null&&P.renderStart(b,H,tt),T=K.get(tt),T.init(H),E.push(T),tt.traverseVisible(function($){$.isLight&&$.layers.test(H.layers)&&(T.pushLight($),$.castShadow&&T.pushShadow($))}),b!==tt&&b.traverseVisible(function($){$.isLight&&$.layers.test(H.layers)&&(T.pushLight($),$.castShadow&&T.pushShadow($))}),T.setupLights(),P!==null&&P.updateLights(T.state.lightsArray),Ut=this.localClippingEnabled,Tt=it.init(this.clippingPlanes,Ut),Tt===!0&&it.setGlobalState(this.clippingPlanes,H),P!==null&&Mt.render(T.state.shadowsArray,tt,H);let Z=new Set;return b.traverse(function($){if(!($.isMesh||$.isPoints||$.isLine||$.isSprite))return;let Et=$.material;if(Et)if(Array.isArray(Et))for(let zt=0;zt<Et.length;zt++){let Ct=Et[zt];ul(Ct,tt,H,$),Z.add(Ct)}else ul(Et,tt,H,$),Z.add(Et)}),T=E.pop(),P!==null&&P.renderEnd(),Z},this.compileAsync=function(b,H,tt=null){let Z=this.compile(b,H,tt);return new Promise($=>{function Et(){if(Z.forEach(function(zt){let Nt=Rt.get(zt).currentProgram;(Nt===void 0||Nt.isReady())&&Z.delete(zt)}),Z.size===0){$(b);return}setTimeout(Et,10)}Jt.get("KHR_parallel_shader_compile")!==null?Et():setTimeout(Et,10)})};let No=null;function Tu(b){No&&No(b)}function fl(){Ii.stop()}function dl(){Ii.start()}let Ii=new nu;Ii.setAnimationLoop(Tu),typeof self<"u"&&Ii.setContext(self),this.setAnimationLoop=function(b){No=b,lt.setAnimationLoop(b),b===null?Ii.stop():Ii.start()},lt.addEventListener("sessionstart",fl),lt.addEventListener("sessionend",dl),this.render=function(b,H){if(H!==void 0&&H.isCamera!==!0){Qt("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(F===!0)return;P!==null&&P.renderStart(b,H);let tt=lt.enabled===!0&&lt.isPresenting===!0,Z=V!==null&&(k===null||tt)&&V.begin(B,k);if(b.matrixWorldAutoUpdate===!0&&b.updateMatrixWorld(),H.parent===null&&H.matrixWorldAutoUpdate===!0&&H.updateMatrixWorld(),lt.enabled===!0&&lt.isPresenting===!0&&(V===null||V.isCompositing()===!1)&&(lt.cameraAutoUpdate===!0&&lt.updateCamera(H),H=lt.getCamera()),b.isScene===!0&&b.onBeforeRender(B,b,H,k),T=K.get(b,E.length),T.init(H),T.state.textureUnits=Ot.getTextureUnits(),E.push(T),Ht.multiplyMatrices(H.projectionMatrix,H.matrixWorldInverse),H.isArrayCamera?Xt.setFromArrayCamera(H):St.setFromProjectionMatrix(Ht,Sn,H.reversedDepth),Ut=this.localClippingEnabled,Tt=it.init(this.clippingPlanes,Ut),C=mt.get(b,_.length),C.init(),_.push(C),this.info.render.frame++,lt.enabled===!0&&lt.isPresenting===!0){let zt=B.xr.getDepthSensingMesh();zt!==null&&Uo(zt,H,-1/0,B.sortObjects)}Uo(b,H,0,B.sortObjects),C.finish(),P!==null&&P.updateLights(T.state.lightsArray),B.sortObjects===!0&&C.sort(ot,ct),Se=lt.enabled===!1||lt.isPresenting===!1||lt.hasDepthSensing()===!1,Se&&bt.addToRenderList(C,b),this.info.autoReset===!0&&this.info.reset(),Tt===!0&&it.beginShadows();let $=T.state.shadowsArray;if(Mt.render($,b,H),Tt===!0&&it.endShadows(),(Z&&V.hasRenderPass())===!1){let zt=C.opaque,Ct=C.transmissive;if(T.setupLights(),H.isArrayCamera){let Nt=H.cameras;if(Ct.length>0)for(let Zt=0,te=Nt.length;Zt<te;Zt++){let xe=Nt[Zt];ml(zt,Ct,b,xe)}Se&&bt.render(b);for(let Zt=0,te=Nt.length;Zt<te;Zt++){let xe=Nt[Zt];pl(C,b,xe,xe.viewport)}}else Ct.length>0&&ml(zt,Ct,b,H),Se&&bt.render(b),pl(C,b,H)}k!==null&&O===0&&(Ot.updateMultisampleRenderTarget(k),Ot.updateRenderTargetMipmap(k)),Z&&V.end(B),b.isScene===!0&&b.onAfterRender(B,b,H),wt.resetDefaultState(),N=-1,z=null,E.pop(),E.length>0?(T=E[E.length-1],Ot.setTextureUnits(T.state.textureUnits),Tt===!0&&it.setGlobalState(B.clippingPlanes,T.state.camera)):T=null,_.pop(),_.length>0?C=_[_.length-1]:C=null,P!==null&&P.renderEnd()};function Uo(b,H,tt,Z){if(b.visible===!1)return;if(b.layers.test(H.layers)){if(b.isGroup)tt=b.renderOrder;else if(b.isLOD)b.autoUpdate===!0&&b.update(H);else if(b.isLight)T.pushLight(b),b.castShadow&&T.pushShadow(b);else if(b.isSprite){let zt=H.isArrayCamera?Xt:St;if(!b.frustumCulled||b.intersectsFrustum(zt)){Z&&Kt.setFromMatrixPosition(b.matrixWorld).applyMatrix4(Ht);let Ct=ut.update(b),Nt=b.material;Nt.visible&&C.push(b,Ct,Nt,tt,Kt.z,null,H)}}else if(b.isMesh||b.isLine||b.isPoints){let zt=H.isArrayCamera?Xt:St;if(!b.frustumCulled||b.intersectsFrustum(zt)){let Ct=ut.update(b),Nt=b.material;if(Z&&(b.boundingSphere!==void 0?(b.boundingSphere===null&&b.computeBoundingSphere(),Kt.copy(b.boundingSphere.center)):(Ct.boundingSphere===null&&Ct.computeBoundingSphere(),Kt.copy(Ct.boundingSphere.center)),Kt.applyMatrix4(b.matrixWorld).applyMatrix4(Ht)),Array.isArray(Nt)){let Zt=Ct.groups;for(let te=0,xe=Zt.length;te<xe;te++){let Vt=Zt[te],pe=Nt[Vt.materialIndex];pe&&pe.visible&&C.push(b,Ct,pe,tt,Kt.z,Vt,H)}}else Nt.visible&&C.push(b,Ct,Nt,tt,Kt.z,null,H)}}}let Et=b.children;for(let zt=0,Ct=Et.length;zt<Ct;zt++)Uo(Et[zt],H,tt,Z)}function pl(b,H,tt,Z){let{opaque:$,transmissive:Et,transparent:zt}=b;T.setupLightsView(tt),Tt===!0&&it.setGlobalState(B.clippingPlanes,tt),Z&&st.viewport(Y.copy(Z)),$.length>0&&Er($,H,tt),Et.length>0&&Er(Et,H,tt),zt.length>0&&Er(zt,H,tt),st.buffers.depth.setTest(!0),st.buffers.depth.setMask(!0),st.buffers.color.setMask(!0),st.setPolygonOffset(!1)}function ml(b,H,tt,Z){if((tt.isScene===!0?tt.overrideMaterial:null)!==null)return;if(T.state.transmissionRenderTarget[Z.id]===void 0){let Vt=Jt.has("EXT_color_buffer_half_float")||Jt.has("EXT_color_buffer_float");T.state.transmissionRenderTarget[Z.id]=new _n(1,1,{generateMipmaps:!0,type:Vt?zn:un,minFilter:li,samples:Math.max(4,pt.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:ve.workingColorSpace})}let Et=T.state.transmissionRenderTarget[Z.id],zt=Z.viewport||Y;Et.setSize(zt.z*B.transmissionResolutionScale,zt.w*B.transmissionResolutionScale);let Ct=B.getRenderTarget(),Nt=B.getActiveCubeFace(),Zt=B.getActiveMipmapLevel();B.setRenderTarget(Et),B.getClearColor(U),W=B.getClearAlpha(),W<1&&B.setClearColor(16777215,.5),B.clear(),Se&&bt.render(tt);let te=B.toneMapping;B.toneMapping=Jn;let xe=Z.viewport;if(Z.viewport!==void 0&&(Z.viewport=void 0),T.setupLightsView(Z),Tt===!0&&it.setGlobalState(B.clippingPlanes,Z),Er(b,tt,Z),Ot.updateMultisampleRenderTarget(Et),Ot.updateRenderTargetMipmap(Et),Jt.has("WEBGL_multisampled_render_to_texture")===!1){let Vt=!1;for(let pe=0,Oe=H.length;pe<Oe;pe++){let Ee=H[pe],{object:Ae,geometry:$e,material:Gt,group:nn}=Ee;if(Gt.side===hn&&Ae.layers.test(Z.layers)){let Te=Gt.side;Gt.side=Je,Gt.needsUpdate=!0,gl(Ae,tt,Z,$e,Gt,nn),Gt.side=Te,Gt.needsUpdate=!0,Vt=!0}}Vt===!0&&(Ot.updateMultisampleRenderTarget(Et),Ot.updateRenderTargetMipmap(Et))}B.setRenderTarget(Ct,Nt,Zt),B.setClearColor(U,W),xe!==void 0&&(Z.viewport=xe),B.toneMapping=te}function Er(b,H,tt){let Z=H.isScene===!0?H.overrideMaterial:null;for(let $=0,Et=b.length;$<Et;$++){let zt=b[$],{object:Ct,geometry:Nt,group:Zt}=zt,te=zt.material;te.allowOverride===!0&&Z!==null&&(te=Z),Ct.layers.test(tt.layers)&&gl(Ct,H,tt,Nt,te,Zt)}}function gl(b,H,tt,Z,$,Et){P!==null&&$.isNodeMaterial&&P.setObject(b,$),b.onBeforeRender(B,H,tt,Z,$,Et),b.modelViewMatrix.multiplyMatrices(tt.matrixWorldInverse,b.matrixWorld),b.normalMatrix.getNormalMatrix(b.modelViewMatrix),$.onBeforeRender(B,H,tt,Z,b,Et),$.transparent===!0&&$.side===hn&&$.forceSinglePass===!1?($.side=Je,$.needsUpdate=!0,B.renderBufferDirect(tt,H,Z,$,b,Et),$.side=On,$.needsUpdate=!0,B.renderBufferDirect(tt,H,Z,$,b,Et),$.side=hn):B.renderBufferDirect(tt,H,Z,$,b,Et),b.onAfterRender(B,H,tt,Z,$,Et)}function _l(b){let H=0;for(let tt of b)tt.texture!==null&&H++;return H}function Ls(b,H,tt){H.isScene!==!0&&(H=be);let Z=Rt.get(b),$=T.state.lights,Et=T.state.shadowsArray,zt=$.state.version,Ct=at.getParameters(b,$.state,Et,H,tt,T.state.lightProbeGridArray),Nt=at.getProgramCacheKey(Ct),Zt=Z.programs;Z.environment=b.isMeshStandardMaterial||b.isMeshLambertMaterial||b.isMeshPhongMaterial?H.environment:null,Z.fog=H.fog;let te=b.isMeshStandardMaterial||b.isMeshLambertMaterial&&!b.envMap||b.isMeshPhongMaterial&&!b.envMap;Z.envMap=I.get(b.envMap||Z.environment,te),Z.envMapRotation=Z.environment!==null&&b.envMap===null?H.environmentRotation:b.envMapRotation,Zt===void 0&&(b.addEventListener("dispose",ce),Zt=new Map,Z.programs=Zt,Z.programVariants=new Map);let xe=Zt.get(Nt);if(xe!==void 0){if(Z.currentProgram===xe&&Z.lightsStateVersion===zt)return vl(b,Ct),xe}else Ct.uniforms=at.getUniforms(b),P!==null&&b.isNodeMaterial&&P.build(b,tt,Ct),b.onBeforeCompile(Ct,B),xe=at.acquireProgram(Ct,Nt),Zt.set(Nt,xe),Z.uniforms=Ct.uniforms;let Vt=Z.uniforms;return(!b.isShaderMaterial&&!b.isRawShaderMaterial||b.clipping===!0)&&(Vt.clippingPlanes=it.uniform),vl(b,Ct),Z.needsLights=Cu(b),Z.lightsStateVersion=zt,Z.needsLights&&(Vt.ambientLightColor.value=$.state.ambient,Vt.sunLights.value=$.state.sun,Vt.sunLightShadows.value=$.state.sunShadow,Vt.directionalLights.value=$.state.directional,Vt.directionalLightShadows.value=$.state.directionalShadow,Vt.spotLights.value=$.state.spot,Vt.spotLightShadows.value=$.state.spotShadow,Vt.rectAreaLights.value=$.state.rectArea,Vt.ltc_1.value=$.state.rectAreaLTC1,Vt.ltc_2.value=$.state.rectAreaLTC2,Vt.pointLights.value=$.state.point,Vt.pointLightShadows.value=$.state.pointShadow,Vt.hemisphereLights.value=$.state.hemi,Vt.sunShadowMatrix.value=$.state.sunShadowMatrix,Vt.sunShadowCascade.value=$.state.sunShadowCascade,Vt.directionalShadowMatrix.value=$.state.directionalShadowMatrix,Vt.spotLightMatrix.value=$.state.spotLightMatrix,Vt.spotLightMap.value=$.state.spotLightMap,Vt.pointShadowMatrix.value=$.state.pointShadowMatrix),Z.numLightProbeGrids=_l(T.state.lightProbeGridArray),Z.currentProgram=xe,Z.uniformsList=null,xe}function wu(b,H,tt,Z,$){let Et=Rt.get(b),zt=Et.currentProgram.id+","+Z+","+$,Ct=Et.programVariants.get(zt);return Ct===void 0?(Ct=Ls(b,H,tt),Et.programVariants.set(zt,Ct)):(Et.currentProgram=Ct,Et.uniformsList=null,Et.outputColorSpace=Z,Et.toneMapping=$),Ct}function xl(b){if(b.uniformsList===null){let H=b.currentProgram.getUniforms();b.uniformsList=Ss.seqWithValue(H.seq,b.uniforms)}return b.uniformsList}function vl(b,H){let tt=Rt.get(b);tt.outputColorSpace=H.outputColorSpace,tt.batching=H.batching,tt.batchingColor=H.batchingColor,tt.instancing=H.instancing,tt.instancingColor=H.instancingColor,tt.instancingMorph=H.instancingMorph,tt.skinning=H.skinning,tt.morphTargets=H.morphTargets,tt.morphNormals=H.morphNormals,tt.morphColors=H.morphColors,tt.morphTargetsCount=H.morphTargetsCount,tt.numClippingPlanes=H.numClippingPlanes,tt.numIntersection=H.numClipIntersection,tt.vertexAlphas=H.vertexAlphas,tt.vertexTangents=H.vertexTangents,tt.toneMapping=H.toneMapping}function Au(b,H,tt,Z,$){H.isScene!==!0&&(H=be),Ot.resetTextureUnits();let Et=H.fog,zt=Z.isMeshStandardMaterial||Z.isMeshLambertMaterial||Z.isMeshPhongMaterial?H.environment:null,Ct=k===null?B.outputColorSpace:k.isXRRenderTarget===!0?k.texture.colorSpace:ve.workingColorSpace,Nt=Z.isMeshStandardMaterial||Z.isMeshLambertMaterial&&!Z.envMap||Z.isMeshPhongMaterial&&!Z.envMap,Zt=I.get(Z.envMap||zt,Nt),te=Z.vertexColors===!0&&!!tt.attributes.color&&tt.attributes.color.itemSize===4,xe=!!tt.attributes.tangent&&(!!Z.normalMap||Z.anisotropy>0),Vt=!!tt.morphAttributes.position,pe=!!tt.morphAttributes.normal,Oe=!!tt.morphAttributes.color,Ee=Jn;Z.toneMapped&&(k===null||k.isXRRenderTarget===!0)&&(Ee=B.toneMapping);let Ae=tt.morphAttributes.position||tt.morphAttributes.normal||tt.morphAttributes.color,$e=Ae!==void 0?Ae.length:0,Gt=Rt.get(Z),nn=T.state.lights;if(Tt===!0&&(Ut===!0||b!==z)){let Le=b===z&&Z.id===N;it.setState(Z,b,Le)}let Te=!1,Pi=!1;Z.version===Gt.__version?Gt.needsLights&&Gt.lightsStateVersion!==nn.state.version||$.isBatchedMesh&&Gt.batching===!1||!$.isBatchedMesh&&Gt.batching===!0||$.isBatchedMesh&&Gt.batchingColor===!0&&$._colorsTexture===null||$.isBatchedMesh&&Gt.batchingColor===!1&&$._colorsTexture!==null||$.isInstancedMesh&&Gt.instancing===!1||!$.isInstancedMesh&&Gt.instancing===!0||$.isSkinnedMesh&&Gt.skinning===!1||!$.isSkinnedMesh&&Gt.skinning===!0||$.isInstancedMesh&&Gt.instancingColor===!0&&$.instanceColor===null||$.isInstancedMesh&&Gt.instancingColor===!1&&$.instanceColor!==null||$.isInstancedMesh&&Gt.instancingMorph===!0&&$.morphTexture===null||$.isInstancedMesh&&Gt.instancingMorph===!1&&$.morphTexture!==null||Gt.envMap!==Zt||Z.fog===!0&&Gt.fog!==Et||Gt.numClippingPlanes!==void 0&&(Gt.numClippingPlanes!==it.numPlanes||Gt.numIntersection!==it.numIntersection)||Gt.vertexAlphas!==te||Gt.vertexTangents!==xe||Gt.morphTargets!==Vt||Gt.morphNormals!==pe||Gt.morphColors!==Oe||Gt.morphTargetsCount!==$e||Gt.numLightProbeGrids!==_l(T.state.lightProbeGridArray)?Te=!0:(Gt.outputColorSpace!==Ct||Gt.toneMapping!==Ee)&&(Pi=!0):(Te=!0,Gt.__version=Z.version);let Ke=Gt.currentProgram;(Te===!0||Pi===!0)&&(Ke=Pi===!0?wu(Z,H,$,Ct,Ee):Ls(Z,H,$),P&&Z.isNodeMaterial&&P.onUpdateProgram(Z,Ke,Gt));let Cr=!1,di=!1,Li=!1,ye=Ke.getUniforms(),Xe=Gt.uniforms;if(st.useProgram(Ke.program)&&(Cr=!0,di=!0,Li=!0),Z.id!==N&&(N=Z.id,di=!0),Cr||z!==b){st.buffers.depth.getReversed()&&b.reversedDepth!==!0&&(b._reversedDepth=!0,b.updateProjectionMatrix()),ye.setValue(D,"projectionMatrix",b.projectionMatrix),ye.setValue(D,"viewMatrix",b.matrixWorldInverse);let ke=ye.map.cameraPosition;ke!==void 0&&ke.setValue(D,ue.setFromMatrixPosition(b.matrixWorld)),pt.logarithmicDepthBuffer&&ye.setValue(D,"logDepthBufFC",2/(Math.log(b.far+1)/Math.LN2)),(Z.isMeshPhongMaterial||Z.isMeshToonMaterial||Z.isMeshLambertMaterial||Z.isMeshBasicMaterial||Z.isMeshStandardMaterial||Z.isShaderMaterial)&&ye.setValue(D,"isOrthographic",b.isOrthographicCamera===!0),z!==b&&(z=b,di=!0,Li=!0)}if(Gt.needsLights&&(nn.state.sunShadowMap.length>0&&ye.setValue(D,"sunShadowMap",nn.state.sunShadowMap,Ot),nn.state.directionalShadowMap.length>0&&ye.setValue(D,"directionalShadowMap",nn.state.directionalShadowMap,Ot),nn.state.spotShadowMap.length>0&&ye.setValue(D,"spotShadowMap",nn.state.spotShadowMap,Ot),nn.state.pointShadowMap.length>0&&ye.setValue(D,"pointShadowMap",nn.state.pointShadowMap,Ot)),$.isSkinnedMesh){ye.setOptional(D,$,"bindMatrix"),ye.setOptional(D,$,"bindMatrixInverse");let Le=$.skeleton;Le&&(Le.boneTexture===null&&Le.computeBoneTexture(),ye.setValue(D,"boneTexture",Le.boneTexture,Ot))}$.isBatchedMesh&&(ye.setOptional(D,$,"batchingTexture"),ye.setValue(D,"batchingTexture",$._matricesTexture,Ot),ye.setOptional(D,$,"batchingIdTexture"),ye.setValue(D,"batchingIdTexture",$._indirectTexture,Ot),ye.setOptional(D,$,"batchingColorTexture"),$._colorsTexture!==null&&ye.setValue(D,"batchingColorTexture",$._colorsTexture,Ot));let In=tt.morphAttributes;if((In.position!==void 0||In.normal!==void 0||In.color!==void 0)&&G.update($,tt,Ke),(di||Gt.receiveShadow!==$.receiveShadow)&&(Gt.receiveShadow=$.receiveShadow,ye.setValue(D,"receiveShadow",$.receiveShadow)),(Z.isMeshStandardMaterial||Z.isMeshLambertMaterial||Z.isMeshPhongMaterial)&&Z.envMap===null&&H.environment!==null&&(Xe.envMapIntensity.value=H.environmentIntensity),Xe.dfgLUT!==void 0&&(Xe.dfgLUT.value=rg()),di){if(ye.setValue(D,"toneMappingExposure",B.toneMappingExposure),Gt.needsLights&&Eu(Xe,Li),Et&&Z.fog===!0&&yt.refreshFogUniforms(Xe,Et),yt.refreshMaterialUniforms(Xe,Z,nt,et,T.state.transmissionRenderTarget[b.id]),Gt.needsLights&&Gt.numLightProbeGrids>0){let Le=y,ke=0;for(let Hn of T.state.lightProbeGridArray)Hn.texture!==null&&(Le.textures[ke]=Hn.texture,Le.min[ke]=Hn.boundingBox.min,Le.max[ke]=Hn.boundingBox.max,Le.resolution[ke]=Hn.resolution,Le.intensity[ke]=Hn.intensity,ke++);for(let Hn in Le)Le[Hn].length=ke;Xe.probesSH.value=Le.textures,Xe.probesMin.value=Le.min,Xe.probesMax.value=Le.max,Xe.probesResolution.value=Le.resolution,Xe.probesIntensity.value=Le.intensity}Ss.upload(D,xl(Gt),Xe,Ot)}if(Z.isShaderMaterial&&Z.uniformsNeedUpdate===!0&&(Ss.upload(D,xl(Gt),Xe,Ot),Z.uniformsNeedUpdate=!1),Z.isSpriteMaterial&&ye.setValue(D,"center",$.center),ye.setValue(D,"modelViewMatrix",$.modelViewMatrix),ye.setValue(D,"normalMatrix",$.normalMatrix),ye.setValue(D,"modelMatrix",$.matrixWorld),Z.uniformsGroups!==void 0){let Le=Z.uniformsGroups;for(let ke=0,Hn=Le.length;ke<Hn;ke++){let yl=Le[ke];At.update(yl,Ke),At.bind(yl,Ke)}}return Ke}function Eu(b,H){b.ambientLightColor.needsUpdate=H,b.sunLights.needsUpdate=H,b.sunLightShadows.needsUpdate=H,b.directionalLights.needsUpdate=H,b.directionalLightShadows.needsUpdate=H,b.pointLights.needsUpdate=H,b.pointLightShadows.needsUpdate=H,b.spotLights.needsUpdate=H,b.spotLightShadows.needsUpdate=H,b.rectAreaLights.needsUpdate=H,b.hemisphereLights.needsUpdate=H}function Cu(b){return b.isMeshLambertMaterial||b.isMeshToonMaterial||b.isMeshPhongMaterial||b.isMeshStandardMaterial||b.isShadowMaterial||b.isShaderMaterial&&b.lights===!0}this.getActiveCubeFace=function(){return L},this.getActiveMipmapLevel=function(){return O},this.getRenderTarget=function(){return k},this.setRenderTargetTextures=function(b,H,tt){let Z=Rt.get(b);Z.__autoAllocateDepthBuffer=b.resolveDepthBuffer===!1,Z.__autoAllocateDepthBuffer===!1&&(Z.__useRenderToTexture=!1),Rt.get(b.texture).__webglTexture=H,Rt.get(b.depthTexture).__webglTexture=Z.__autoAllocateDepthBuffer?void 0:tt,Z.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(b,H){let tt=Rt.get(b);tt.__webglFramebuffer=H,tt.__useDefaultFramebuffer=H===void 0},this.setRenderTarget=function(b,H=0,tt=0){k=b,L=H,O=tt;let Z=null,$=!1,Et=!1;if(b){let Ct=Rt.get(b);if(Ct.__useDefaultFramebuffer!==void 0){st.bindFramebuffer(D.FRAMEBUFFER,Ct.__webglFramebuffer),Y.copy(b.viewport),j.copy(b.scissor),dt=b.scissorTest,st.viewport(Y),st.scissor(j),st.setScissorTest(dt),N=-1;return}else if(Ct.__webglFramebuffer===void 0)Ot.setupRenderTarget(b);else if(Ct.__hasExternalTextures)Ot.rebindTextures(b,Rt.get(b.texture).__webglTexture,Rt.get(b.depthTexture).__webglTexture);else if(b.depthBuffer){let te=b.depthTexture;if(Ct.__boundDepthTexture!==te){if(te!==null&&Rt.has(te)&&(b.width!==te.image.width||b.height!==te.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");Ot.setupDepthRenderbuffer(b)}}let Nt=b.texture;(Nt.isData3DTexture||Nt.isDataArrayTexture||Nt.isCompressedArrayTexture)&&(Et=!0);let Zt=Rt.get(b).__webglFramebuffer;b.isWebGLCubeRenderTarget?(Array.isArray(Zt[H])?Z=Zt[H][tt]:Z=Zt[H],$=!0):b.samples>0&&Ot.useMultisampledRTT(b)===!1?Z=Rt.get(b).__webglMultisampledFramebuffer:Array.isArray(Zt)?Z=Zt[tt]:Z=Zt,Y.copy(b.viewport),j.copy(b.scissor),dt=b.scissorTest}else Y.copy(ht).multiplyScalar(nt).round(),j.copy(gt).multiplyScalar(nt).round(),dt=vt;if(tt!==0&&(Z=S),st.bindFramebuffer(D.FRAMEBUFFER,Z)&&st.drawBuffers(b,Z),st.viewport(Y),st.scissor(j),st.setScissorTest(dt),$){let Ct=Rt.get(b.texture);D.framebufferTexture2D(D.FRAMEBUFFER,D.COLOR_ATTACHMENT0,D.TEXTURE_CUBE_MAP_POSITIVE_X+H,Ct.__webglTexture,tt)}else if(Et){let Ct=H;for(let Nt=0;Nt<b.textures.length;Nt++){let Zt=Rt.get(b.textures[Nt]);D.framebufferTextureLayer(D.FRAMEBUFFER,D.COLOR_ATTACHMENT0+Nt,Zt.__webglTexture,tt,Ct)}}else if(b!==null&&tt!==0){let Ct=Rt.get(b.texture);D.framebufferTexture2D(D.FRAMEBUFFER,D.COLOR_ATTACHMENT0,D.TEXTURE_2D,Ct.__webglTexture,tt)}N=-1};function Ml(b){let H=Rt.get(b);return(H.__readFormat!==b.format||H.__readType!==b.type)&&(H.__readFormat=b.format,H.__readType=b.type,H.__formatReadable=pt.textureFormatReadable(b.format),H.__typeReadable=pt.textureTypeReadable(b.type)),H}this.readRenderTargetPixels=function(b,H,tt,Z,$,Et,zt,Ct=0){if(!(b&&b.isWebGLRenderTarget)){Qt("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let Nt=Rt.get(b).__webglFramebuffer;if(b.isWebGLCubeRenderTarget&&zt!==void 0&&(Nt=Nt[zt]),Array.isArray(Nt)&&(Nt=Nt[0]),Nt){let Zt=st.getBoundFramebuffer(D.READ_FRAMEBUFFER);st.bindFramebuffer(D.READ_FRAMEBUFFER,Nt);try{let te=b.textures[Ct],xe=te.format,Vt=te.type;b.textures.length>1&&D.readBuffer(D.COLOR_ATTACHMENT0+Ct);let pe=Ml(te);if(pe.__formatReadable===!1){Qt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(pe.__typeReadable===!1){Qt("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}H>=0&&H<=b.width-Z&&tt>=0&&tt<=b.height-$&&D.readPixels(H,tt,Z,$,_t.convert(xe),_t.convert(Vt),Et)}finally{st.bindFramebuffer(D.READ_FRAMEBUFFER,Zt)}}},this.readRenderTargetPixelsAsync=async function(b,H,tt,Z,$,Et,zt,Ct=0){if(!(b&&b.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let Nt=Rt.get(b).__webglFramebuffer;if(b.isWebGLCubeRenderTarget&&zt!==void 0&&(Nt=Nt[zt]),Array.isArray(Nt)&&(Nt=Nt[0]),Nt)if(H>=0&&H<=b.width-Z&&tt>=0&&tt<=b.height-$){let Zt=st.getBoundFramebuffer(D.READ_FRAMEBUFFER);st.bindFramebuffer(D.READ_FRAMEBUFFER,Nt);let te=b.textures[Ct],xe=te.format,Vt=te.type;b.textures.length>1&&D.readBuffer(D.COLOR_ATTACHMENT0+Ct);let pe=Ml(te);if(pe.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(pe.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let Oe=D.createBuffer();D.bindBuffer(D.PIXEL_PACK_BUFFER,Oe),D.bufferData(D.PIXEL_PACK_BUFFER,Et.byteLength,D.STREAM_READ),D.readPixels(H,tt,Z,$,_t.convert(xe),_t.convert(Vt),0),D.bindBuffer(D.PIXEL_PACK_BUFFER,null),st.bindFramebuffer(D.READ_FRAMEBUFFER,Zt);let Ee=D.fenceSync(D.SYNC_GPU_COMMANDS_COMPLETE,0);return D.flush(),await Rh(D,Ee,4),D.bindBuffer(D.PIXEL_PACK_BUFFER,Oe),D.getBufferSubData(D.PIXEL_PACK_BUFFER,0,Et),D.bindBuffer(D.PIXEL_PACK_BUFFER,null),D.deleteBuffer(Oe),D.deleteSync(Ee),Et}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(b,H=null,tt=0){let Z=Math.pow(2,-tt),$=Math.floor(b.image.width*Z),Et=Math.floor(b.image.height*Z),zt=H!==null?H.x:0,Ct=H!==null?H.y:0;Ot.setTexture2D(b,0),st.activeTexture(D.TEXTURE0),D.copyTexSubImage2D(D.TEXTURE_2D,tt,0,0,zt,Ct,$,Et),st.unbindTexture()},this.copyTextureToTexture=function(b,H,tt=null,Z=null,$=0,Et=0){let zt,Ct,Nt,Zt,te,xe,Vt,pe,Oe,Ee=b.isCompressedTexture?b.mipmaps[Et]:b.image;if(tt!==null)zt=tt.max.x-tt.min.x,Ct=tt.max.y-tt.min.y,Nt=tt.isBox3?tt.max.z-tt.min.z:1,Zt=tt.min.x,te=tt.min.y,xe=tt.isBox3?tt.min.z:0;else{let ye=Math.pow(2,-$);zt=Math.floor(b.width*ye),Ct=Math.floor(b.height*ye),b.isDataArrayTexture?Nt=Ee.depth:b.isData3DTexture?Nt=Math.floor(Ee.depth*ye):Nt=1,Zt=0,te=0,xe=0}Z!==null?(Vt=Z.x,pe=Z.y,Oe=Z.z):(Vt=0,pe=0,Oe=0);let Ae=_t.convert(H.format),$e=_t.convert(H.type),Gt;H.isData3DTexture?(Ot.setTexture3D(H,0),Gt=D.TEXTURE_3D):H.isDataArrayTexture||H.isCompressedArrayTexture?(Ot.setTexture2DArray(H,0),Gt=D.TEXTURE_2D_ARRAY):(Ot.setTexture2D(H,0),Gt=D.TEXTURE_2D),st.activeTexture(D.TEXTURE0),st.pixelStorei(D.UNPACK_FLIP_Y_WEBGL,H.flipY),st.pixelStorei(D.UNPACK_PREMULTIPLY_ALPHA_WEBGL,H.premultiplyAlpha),st.pixelStorei(D.UNPACK_ALIGNMENT,H.unpackAlignment);let nn=st.getParameter(D.UNPACK_ROW_LENGTH),Te=st.getParameter(D.UNPACK_IMAGE_HEIGHT),Pi=st.getParameter(D.UNPACK_SKIP_PIXELS),Ke=st.getParameter(D.UNPACK_SKIP_ROWS),Cr=st.getParameter(D.UNPACK_SKIP_IMAGES);st.pixelStorei(D.UNPACK_ROW_LENGTH,Ee.width),st.pixelStorei(D.UNPACK_IMAGE_HEIGHT,Ee.height),st.pixelStorei(D.UNPACK_SKIP_PIXELS,Zt),st.pixelStorei(D.UNPACK_SKIP_ROWS,te),st.pixelStorei(D.UNPACK_SKIP_IMAGES,xe);let di=b.isDataArrayTexture||b.isData3DTexture,Li=H.isDataArrayTexture||H.isData3DTexture;if(b.isDepthTexture){let ye=Rt.get(b),Xe=Rt.get(H),In=Rt.get(ye.__renderTarget),Le=Rt.get(Xe.__renderTarget);st.bindFramebuffer(D.READ_FRAMEBUFFER,In.__webglFramebuffer),st.bindFramebuffer(D.DRAW_FRAMEBUFFER,Le.__webglFramebuffer);for(let ke=0;ke<Nt;ke++)di&&(D.framebufferTextureLayer(D.READ_FRAMEBUFFER,D.COLOR_ATTACHMENT0,Rt.get(b).__webglTexture,$,xe+ke),D.framebufferTextureLayer(D.DRAW_FRAMEBUFFER,D.COLOR_ATTACHMENT0,Rt.get(H).__webglTexture,Et,Oe+ke)),D.blitFramebuffer(Zt,te,Zt+zt,te+Ct,Vt,pe,Vt+zt,pe+Ct,D.DEPTH_BUFFER_BIT,D.NEAREST);st.bindFramebuffer(D.READ_FRAMEBUFFER,null),st.bindFramebuffer(D.DRAW_FRAMEBUFFER,null)}else if($!==0||b.isRenderTargetTexture||Rt.has(b)){let ye=Rt.get(b),Xe=Rt.get(H);st.bindFramebuffer(D.READ_FRAMEBUFFER,w),st.bindFramebuffer(D.DRAW_FRAMEBUFFER,R);for(let In=0;In<Nt;In++)di?D.framebufferTextureLayer(D.READ_FRAMEBUFFER,D.COLOR_ATTACHMENT0,ye.__webglTexture,$,xe+In):D.framebufferTexture2D(D.READ_FRAMEBUFFER,D.COLOR_ATTACHMENT0,D.TEXTURE_2D,ye.__webglTexture,$),Li?D.framebufferTextureLayer(D.DRAW_FRAMEBUFFER,D.COLOR_ATTACHMENT0,Xe.__webglTexture,Et,Oe+In):D.framebufferTexture2D(D.DRAW_FRAMEBUFFER,D.COLOR_ATTACHMENT0,D.TEXTURE_2D,Xe.__webglTexture,Et),$!==0?D.blitFramebuffer(Zt,te,Zt+zt,te+Ct,Vt,pe,Vt+zt,pe+Ct,D.COLOR_BUFFER_BIT,D.NEAREST):Li?D.copyTexSubImage3D(Gt,Et,Vt,pe,Oe+In,Zt,te,zt,Ct):D.copyTexSubImage2D(Gt,Et,Vt,pe,Zt,te,zt,Ct);st.bindFramebuffer(D.READ_FRAMEBUFFER,null),st.bindFramebuffer(D.DRAW_FRAMEBUFFER,null)}else Li?b.isDataTexture||b.isData3DTexture?D.texSubImage3D(Gt,Et,Vt,pe,Oe,zt,Ct,Nt,Ae,$e,Ee.data):H.isCompressedArrayTexture?D.compressedTexSubImage3D(Gt,Et,Vt,pe,Oe,Ee.width,Ee.height,Nt,Ae,Ee.data):D.texSubImage3D(Gt,Et,Vt,pe,Oe,zt,Ct,Nt,Ae,$e,Ee):b.isDataTexture?D.texSubImage2D(D.TEXTURE_2D,Et,Vt,pe,zt,Ct,Ae,$e,Ee.data):b.isCompressedTexture?D.compressedTexSubImage2D(D.TEXTURE_2D,Et,Vt,pe,Ee.width,Ee.height,Ae,Ee.data):D.texSubImage2D(D.TEXTURE_2D,Et,Vt,pe,zt,Ct,Ae,$e,Ee);st.pixelStorei(D.UNPACK_ROW_LENGTH,nn),st.pixelStorei(D.UNPACK_IMAGE_HEIGHT,Te),st.pixelStorei(D.UNPACK_SKIP_PIXELS,Pi),st.pixelStorei(D.UNPACK_SKIP_ROWS,Ke),st.pixelStorei(D.UNPACK_SKIP_IMAGES,Cr),Et===0&&H.generateMipmaps===!0&&H.mipmapsAutoUpdate===!0&&D.generateMipmap(Gt),st.unbindTexture()},this.initRenderTarget=function(b){Rt.get(b).__webglFramebuffer===void 0&&Ot.setupRenderTarget(b)},this.initTexture=function(b){b.isCubeTexture?Ot.setTextureCube(b,0):b.isData3DTexture?Ot.setTexture3D(b,0):b.isDataArrayTexture||b.isCompressedArrayTexture?Ot.setTexture2DArray(b,0):Ot.setTexture2D(b,0),st.unbindTexture()},this.resetState=function(){L=0,O=0,k=null,st.reset(),wt.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return Sn}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(t){this._outputColorSpace=t;let e=this.getContext();e.drawingBufferColorSpace=ve._getDrawingBufferColorSpace(t),e.unpackColorSpace=ve._getUnpackColorSpace()}};var he=Math.PI,ae=he*2,qt=(i,t=0,e=1)=>i<t?t:i>e?e:i,Ft=(i,t,e)=>i+(t-i)*e,Lt=(i,t,e)=>{let n=qt((e-i)/(t-i));return n*n*(3-2*n)};var ag=i=>i<=.04045?i/12.92:Math.pow((i+.055)/1.055,2.4),ft=i=>[1,3,5].map(t=>ag(parseInt(i.slice(t,t+2),16)/255)),oe=(i,t,e)=>[Ft(i[0],t[0],e),Ft(i[1],t[1],e),Ft(i[2],t[2],e)],jn=(i,t,e,n,s,r,a)=>Math.sqrt((i-n)*(i-n)+(t-s)*(t-s)+(e-r)*(e-r))-a,de=(i,t,e,n,s,r,a,o,c)=>{i-=n,t-=s,e-=r;let l=i/a,h=t/o,d=e/c,u=Math.sqrt(l*l+h*h+d*d),m=l/a,g=h/o,x=d/c,p=Math.sqrt(m*m+g*g+x*x);return p<1e-9?-Math.min(a,o,c):u*(u-1)/p},Ie=(i,t,e,n,s,r,a,o,c,l,h=l)=>{let d=a-n,u=o-s,m=c-r,g=i-n,x=t-s,p=e-r,f=qt((g*d+x*u+p*m)/(d*d+u*u+m*m)),M=g-d*f,A=x-u*f,y=p-m*f;return Math.sqrt(M*M+A*A+y*y)-(l+(h-l)*f)};var $t=(i,t,e)=>{let n=Math.max(e-Math.abs(i-t),0)/e;return Math.min(i,t)-n*n*e*.25},En=(i,t,e)=>-$t(-i,t,e),me=(i,t,e)=>-$t(-i,-t,e),kn=(i,t,e)=>{let n=Math.imul(i,374761393)+Math.imul(t,668265263)+Math.imul(e,2147483647)|0;return n=Math.imul(n^n>>>13,1274126177),((n^n>>>16)>>>0)/4294967296},Pe=(i,t,e)=>{let n=Math.floor(i),s=Math.floor(t),r=Math.floor(e),a=i-n,o=t-s,c=e-r;a=a*a*(3-2*a),o=o*o*(3-2*o),c=c*c*(3-2*c);let l=Ft;return l(l(l(kn(n,s,r),kn(n+1,s,r),a),l(kn(n,s+1,r),kn(n+1,s+1,r),a),o),l(l(kn(n,s,r+1),kn(n+1,s,r+1),a),l(kn(n,s+1,r+1),kn(n+1,s+1,r+1),a),o),c)*2-1},Xi=(i,t,e)=>{let n=Math.floor(i),s=Math.floor(t),r=Math.floor(e),a=9;for(let o=-1;o<2;o++)for(let c=-1;c<2;c++)for(let l=-1;l<2;l++){let h=n+o,d=s+c,u=r+l,m=h+.15+.7*kn(h,d,u)-i,g=d+.15+.7*kn(h+51,d,u)-t,x=u+.15+.7*kn(h,d+77,u)-e,p=m*m+g*g+x*x;p<a&&(a=p)}return Math.sqrt(a)};function ge(i,[t,e,n,s,r,a],o,{pinta:c,ao:l=18,uvR:h=120}={}){let d=Math.ceil((s-t)/o)+2,u=Math.ceil((r-e)/o)+2,m=Math.ceil((a-n)/o)+2,g=d*u,x=new Float32Array(g*m),p=4;for(let P=0;P<m;P+=p)for(let S=0;S<u;S+=p)for(let w=0;w<d;w+=p){let R=i(t+(w+1.5)*o,e+(S+1.5)*o,n+(P+1.5)*o),L=Math.abs(R)>o*p*1.3,O=Math.min(P+p,m),k=Math.min(S+p,u),N=Math.min(w+p,d);for(let z=P;z<O;z++)for(let Y=S;Y<k;Y++)for(let j=w;j<N;j++)x[j+d*Y+g*z]=L?R:i(t+j*o,e+Y*o,n+z*o)}let f=new Int32Array(g*m).fill(-1),M=[],A=[],y=new Float32Array(8),C=[[0,1],[2,3],[4,5],[6,7],[0,2],[1,3],[4,6],[5,7],[0,4],[1,5],[2,6],[3,7]];for(let P=0;P<m-1;P++)for(let S=0;S<u-1;S++)for(let w=0;w<d-1;w++){let R=w+d*S+g*P,L=0;for(let Y=0;Y<8;Y++)y[Y]=x[R+(Y&1)+(Y>>1&1)*d+(Y>>2)*g],y[Y]<0&&L++;if(!L||L===8)continue;let O=0,k=0,N=0,z=0;for(let[Y,j]of C)if(y[Y]<0!=y[j]<0){let dt=y[Y]/(y[Y]-y[j]);O+=(Y&1)+((j&1)-(Y&1))*dt,k+=(Y>>1&1)+((j>>1&1)-(Y>>1&1))*dt,N+=(Y>>2)+((j>>2)-(Y>>2))*dt,z++}f[R]=M.length/3,M.push(t+(w+O/z)*o,e+(S+k/z)*o,n+(P+N/z)*o)}let T=(P,S,w,R,L)=>{P=f[P],S=f[S],w=f[w],R=f[R],!(P<0||S<0||w<0||R<0)&&(L?A.push(P,S,w,P,w,R):A.push(P,w,S,P,R,w))};for(let P=1;P<m-1;P++)for(let S=1;S<u-1;S++)for(let w=1;w<d-1;w++){let R=w+d*S+g*P,L=x[R]<0;L!==x[R+1]<0&&T(R,R-d,R-d-g,R-g,L),L!==x[R+d]<0&&T(R,R-g,R-g-1,R-1,L),L!==x[R+g]<0&&T(R,R-1,R-1-d,R-d,L)}let _=M.length/3,E=new Float32Array(_*3),V=new Float32Array(_*3),B=new Float32Array(_*2),F=o*.4;for(let P=0;P<_;P++){let S=M[P*3],w=M[P*3+1],R=M[P*3+2],L,O,k,N;for(let j=0;j<3;j++)if(L=i(S+F,w,R)-i(S-F,w,R),O=i(S,w+F,R)-i(S,w-F,R),k=i(S,w,R+F)-i(S,w,R-F),N=Math.sqrt(L*L+O*O+k*k)||1,j<2){let dt=qt(i(S,w,R)/(N/(2*F)),-o*.6,o*.6);S-=L/N*dt,w-=O/N*dt,R-=k/N*dt}M[P*3]=S,M[P*3+1]=w,M[P*3+2]=R,L/=N,O/=N,k/=N,E[P*3]=L,E[P*3+1]=O,E[P*3+2]=k;let z=.62+.38*qt(i(S+L*l,w+O*l,R+k*l)/l),Y=c?c(S,w,R,L,O,k):[1,1,1];V[P*3]=Y[0]*z,V[P*3+1]=Y[1]*z,V[P*3+2]=Y[2]*z,B[P*2]=Math.atan2(S,R)*h/150,B[P*2+1]=w/150}return pr(M,E,V,B,A)}var pr=(i,t,e,n,s)=>{let r=new wn,a=(o,c)=>new Ye(o instanceof Float32Array?o:new Float32Array(o),c);return r.setAttribute("position",a(i,3)),r.setAttribute("normal",a(t,3)),r.setAttribute("color",a(e,3)),r.setAttribute("uv",a(n,2)),r.setIndex(s),r},xt={s:(i,t)=>[i[0]-t[0],i[1]-t[1],i[2]-t[2]],m:(i,t)=>[i[0]+t[0],i[1]+t[1],i[2]+t[2]],e:(i,t)=>[i[0]*t,i[1]*t,i[2]*t],p:(i,t)=>i[0]*t[0]+i[1]*t[1]+i[2]*t[2],x:(i,t)=>[i[1]*t[2]-i[2]*t[1],i[2]*t[0]-i[0]*t[2],i[0]*t[1]-i[1]*t[0]],c:i=>Math.sqrt(i[0]*i[0]+i[1]*i[1]+i[2]*i[2]),n:i=>{let t=Math.sqrt(i[0]*i[0]+i[1]*i[1]+i[2]*i[2])||1;return[i[0]/t,i[1]/t,i[2]/t]},l:(i,t,e)=>[Ft(i[0],t[0],e),Ft(i[1],t[1],e),Ft(i[2],t[2],e)]};function qe(i,t){let e=[0];for(let c=1;c<i.length;c++)e.push(e[c-1]+xt.c(xt.s(i[c],i[c-1])));let n=e[e.length-1],s=i.length,r=c=>{let l=1;for(;l<s-1&&c>e[l];)l++;let h=(c-e[l-1])/(e[l]-e[l-1]||1);return xt.l(i[l-1],i[l],h)},a=[-1,-.5,0,.5,1],o=[1,2,3,2,1];return{L:n,em:c=>{let l=0,h=0,d=0;for(let u=0;u<5;u++){let m=r(c+a[u]*t);l+=m[0]*o[u],h+=m[1]*o[u],d+=m[2]*o[u]}return[l/9,h/9,d/9]}}}var Ue=class{constructor(t,{nu:e=18,nv:n=14,raio:s,pinta:r,capa:a=[1,1],de:o=0,ate:c=1}){let l=[],h=s(o,0),d=s(c,0),u=4;if(a[0])for(let f=0;f<u;f++){let M=f/u*he/2;l.push([o,-h*Math.cos(M)*a[0],Math.sin(M)])}for(let f=0;f<=e;f++)l.push([Ft(o,c,f/e),0,1]);if(a[1])for(let f=u-1;f>=0;f--){let M=f/u*he/2;l.push([c,d*Math.cos(M)*a[1],Math.sin(M)])}this.A=l,this.nv=n;let m=l.length*(n+1),g=new Float32Array(m*3),x=new Float32Array(m*2),p=[];this.R=new Float32Array(m),l.forEach(([f,,M],A)=>{let y=r(f);for(let C=0;C<=n;C++){let T=A*(n+1)+C;this.R[T]=s(f,C/n*ae)*M,g.set(y,T*3),x[T*2]=C/n*1.2,x[T*2+1]=f*1.6}});for(let f=0;f<l.length-1;f++)for(let M=0;M<n;M++){let A=f*(n+1)+M,y=A+n+1;p.push(A,A+1,y,A+1,y+1,y)}this.g=pr(new Float32Array(m*3),new Float32Array(m*3),g,x,p),this.malha=new ne(this.g,t),this.malha.frustumCulled=!1,this.malha.castShadow=this.malha.receiveShadow=!0}segue(t,e=[0,0,1],n=1){let s=this.g.attributes.position.array,r=this.g.attributes.normal.array,a=this.nv,o=this.A;for(let c=0;c<o.length;c++){let l=o[c][0]*t.L+o[c][1]*n,h=t.em(l),d=xt.n(xt.s(t.em(l+2),t.em(l-2))),u=xt.n(xt.x(d,e)),m=xt.x(u,d),g=Math.max(0,c-1),x=Math.min(o.length-1,c+1),p=(o[x][0]-o[g][0])*t.L+(o[x][1]-o[g][1])*n||1;for(let f=0;f<=a;f++){let M=c*(a+1)+f,A=f/a*ae,y=Math.cos(A),C=Math.sin(A),T=this.R[M]*n,_=m[0]*y+u[0]*C,E=m[1]*y+u[1]*C,V=m[2]*y+u[2]*C,B=qt((this.R[x*(a+1)+f]-this.R[g*(a+1)+f])*n/p,-6,6),F=1/Math.sqrt(1+B*B);s[M*3]=h[0]+_*T,s[M*3+1]=h[1]+E*T,s[M*3+2]=h[2]+V*T,r[M*3]=(_-d[0]*B)*F,r[M*3+1]=(E-d[1]*B)*F,r[M*3+2]=(V-d[2]*B)*F}}this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=!0}},fn=class{constructor(t,e,n,s,r=!1){this.nu=e,this.nv=n,this.fecha=r;let a=(e+1)*(n+1),o=new Float32Array(a*3),c=new Float32Array(a*2),l=[];for(let h=0;h<=n;h++)for(let d=0;d<=e;d++){let u=h*(e+1)+d;o.set(s(d/e,h/n),u*3),c[u*2]=d/e*4,c[u*2+1]=h/n*2,d<e&&h<n&&l.push(u,u+e+1,u+1,u+1,u+e+1,u+e+2)}this.g=pr(new Float32Array(a*3),new Float32Array(a*3),o,c,l),this.malha=new ne(this.g,t),this.malha.frustumCulled=!1,this.malha.castShadow=this.malha.receiveShadow=!0}forma(t){let e=this.g.attributes.position.array,n=this.g.attributes.normal.array,{nu:s,nv:r,fecha:a}=this;for(let c=0;c<=r;c++)for(let l=0;l<=s;l++){let h=t(l/s,c/r);e.set(h,(c*(s+1)+l)*3)}let o=(c,l)=>{a?c=(c+s)%s:c=qt(c,0,s),l=qt(l,0,r);let h=(l*(s+1)+c)*3;return[e[h],e[h+1],e[h+2]]};for(let c=0;c<=r;c++)for(let l=0;l<=s;l++){let h=xt.n(xt.x(xt.s(o(l,c+1),o(l,c-1)),xt.s(o(l+1,c),o(l-1,c))));n.set(h,(c*(s+1)+l)*3)}this.g.attributes.position.needsUpdate=this.g.attributes.normal.needsUpdate=!0}};var mr=-61;function og(i){let{mand:t=97,nar:e=1,quei:n=1,boch:s=1,velho:r=0}=i;return(a,o,c)=>{let l=Math.abs(a),h=de(a,o,c,0,24,-8,117,120,112);h=$t(h,de(a,o,c,0,-46,5,t,86,91),50),h=$t(h,jn(l,o,c,57,-34-r*8,55,40*s),36),h=$t(h,de(a,o,c,0,-101,54,38*n,31*n,32*n),36),h=En(h,jn(l,o,c,48,9,128,31),26),h=$t(h,Ie(a,o,c,0,16,99,0,-14,116,8,11.5),18),h=$t(h,de(a,o,c,0,-23,119,17*e,14.5,16),11),h=$t(h,jn(l,o,c,17.5*e,-27,108,11.5),9);let d=de(l,o,c,120,-6,-10,15,33,23);if(d=En(d,de(l,o,c,134,-4,0,12,20,13),8),h=$t(h,d,10),r){h+=2.2*Math.exp(-Math.pow((o-84-3*Math.cos(a/22))/4.5,2))*Lt(70,40,l)*(c>0)+2*Math.exp(-Math.pow((o-68-3*Math.cos(a/20))/4,2))*Lt(62,34,l)*(c>0);let u=Math.abs((l-30)*.86+(o+38)*.5);h+=3*Math.exp(-u*u/18)*Lt(-74,-58,o)*Lt(-14,-30,o)*(c>0)}return h+1.1*Pe(a/31+7,o/31,c/31)}}var gr=[[0,76],[35,72],[56,58],[70,24],[82,2],[92,30],[118,26],[140,-40],[180,-66]],cg=[[0,-40],[24,-41],[42,-60],[62,-46],[80,-6],[96,4],[110,-60],[180,-150]],Yi=(i,t,e)=>{let n=Math.atan2(Math.abs(t),e)*180/he,s=1;for(;s<i.length-1&&n>i[s][0];)s++;let r=Lt(0,1,(n-i[s-1][0])/(i[s][0]-i[s-1][0]));return Ft(i[s-1][1],i[s][1],r)},lg=[-190,-160,-214,190,260,180],Eo={curto:(i,t)=>[(e,n,s)=>me(i(e,n,s)-9-3.4*(1.1-1.8*Xi(e/15,n/15,s/15)),(Yi(gr,e,s)-n)*.8,8),4.6,t],careca:(i,t)=>[(e,n,s)=>me(me(i(e,n,s)-7-3*(1.1-1.8*Xi(e/14,n/14,s/14)),(Yi(gr,e,s)-n)*.8,8),n-46+20*Lt(0,-90,s),14),4.6,t],black:(i,t)=>[(e,n,s)=>de(e,n,s,0,64,-50,168,146,136)-9*(1.15-1.9*Xi(e/27,n/27,s/27)),6,t],cachos:(i,t)=>[(e,n,s)=>{let r=Math.abs(e),a=de(e,n,s,0,60,-48,150,124,124);return a=$t(a,de(r,n,s,106,-34,-32,56,104,70),30),a=$t(a,de(e,n,s,0,-34,-88,132,112,62),30),a-13*(1.12-1.9*Xi(e/29,n/24,s/29))},5,t],coque:(i,t)=>[(e,n,s)=>{let r=Math.atan2(e,s+48+(n-60)*.2),a=me(i(e,n,s)-9-2.2*Math.sin(r*26)*Lt(150,60,n),(Yi(gr,e,s)-n)*.8,8),o=e,c=n-164,l=s+40,h=Math.atan2(o,l),d=Math.sqrt(o*o+l*l);return $t(a,de(e,n,s,0,164,-40,54,40,52)-2.6*Math.sin(h+d*.36),10)},4.6,t],longo:(i,t)=>[(e,n,s)=>{let r=Math.atan2(e,s+30),a=2.2*Math.sin(r*30),o=me(i(e,n,s)-12-a,(Yi(gr,e,s)-n)*.8,8),c=de(e,n,s,0,-40,-52,136,150,78)-a;return $t(o,me(me(c,s-16-26*Lt(60,-60,n),10),-n-176,16),16)},5.5,t],trancas:(i,t)=>[(e,n,s)=>{let r=Math.atan2(e,s+20),o=me(i(e,n,s)-9-3*Math.cos(r*22),(Yi(gr,e,s)-n)*.8,7);for(let c=0;c<7;c++){let l=(105+c*25)*he/180,h=Math.sin(l)*112,d=Math.cos(l)*100-14,u=(n+400)%26-13;o=$t(o,Ie(e,n,s,h,40,d,h*1.05,-190,d*1.02,13+1.5*Math.cos(u/26*ae)),5)}return o},5.5,t],pano:(i,t)=>[(e,n,s)=>{let r=me(i(e,n,s)-12,(Yi([[0,64],[60,52],[95,24],[180,-40]],e,s)-n)*.9,8),a=[[52,0,.1,127,121,25],[78,4,-.13,122,117,26],[106,6,.12,106,104,26],[131,4,-.1,80,80,26]];for(let[h,d,u,m,g,x]of a){let p=n-h-u*e-.16*(s+10),f=e/m,M=(s+10-d)/g,A=Math.sqrt(f*f+M*M)||1e-6,y=(A-1)*Math.min(m,g);r=$t(r,Math.sqrt(y*y*.9+p*p)-x,7)}r=$t(r,de(e,n,s,0,150,-4,58,30,56),12);let o=e-26,c=n-116,l=s-104;return $t(r,Math.sqrt(o*o*.8+c*c*1.3+l*l)-27-2*Math.sin(Math.atan2(c,o)*3+Math.hypot(o,c)*.3),8)},5.5,t]},nl=(i,t,e,n,s,r,a)=>{let o=Math.sqrt(i*i/(n*n)+e*e/(s*s)),c=(o-1)*Math.min(n,s),l=Math.abs(t-a)-r;return Math.min(Math.max(c,l),0)+Math.sqrt(Math.max(c,0)**2+Math.max(l,0)**2)-3.5},il=(i,t,e,n,s,r,a,o,c)=>{let l=(t-r)/(a-r),h=c(qt(l)),d=(Math.sqrt(i*i/(n*n*h*h)+e*e/(s*s*h*h))-1)*Math.min(n,s)*h+o,u=Math.max(t-a+o,r-t+o);return Math.min(Math.max(d,u),0)+Math.sqrt(Math.max(d,0)**2+Math.max(u,0)**2)-o},sl={panama:{b:[-215,30,-205,215,225,205],h:5.2,tira:[92,119],a:124,c:122,y0:66,y1:184,af:i=>1.03-.13*i,f:(i,t,e)=>{let n=80+11*(i/190)**2-13*(e/176)**2,s=il(i,t,e,124,122,66,184,20,r=>1.03-.13*r);return s=En(s,Ie(i,t,e,0,204,-70,0,196,66,20),34),s=En(s,jn(Math.abs(i),t,e,74,174,96,26),40),$t(s,nl(i,t,e,190,176,2.5,n),9)+.8*Pe(i/24,t/24,e/24)}},cartola:{b:[-205,30,-195,205,300,195],h:5.2,tira:[94,136],a:118,c:116,y0:64,y1:266,af:i=>1-.1*Math.sin(i*he)+.05*i,f:(i,t,e)=>{let n=82+20*(i/176)**2*Lt(60,176,Math.abs(i))-9*(e/166)**2,s=il(i,t,e,118,116,64,266,9,r=>1-.1*Math.sin(r*he)+.05*r);return $t(s,nl(i,t,e,176,166,3,n),8)+1.1*Pe(i/26,t/26,e/26)}},palha:{b:[-240,24,-230,240,205,230],h:5.2,tira:[88,106],a:122,c:120,y0:64,y1:170,af:i=>1.02-.1*i,f:(i,t,e)=>{let n=Math.sqrt(i*i+e*e),s=78-14*Lt(130,215,n)+6*Math.sin(Math.atan2(e,i)*3),r=il(i,t,e,122,120,64,170,46,a=>1.02-.1*a);return $t(r,nl(i,t,e,214,204,2.5,s),9)-1.5*Math.sin(n/3.6)*Math.sin(Math.atan2(e,i)*46)}}};function du(i,t){let e=new re,n=og(i),s=ft(i.pele),r=ft("#b3402c"),a=oe(s,ft("#1c0a06"),.5),o=ft(i.corC||"#1d1512"),c=i.mulher?1:0,l=i.fino||4.4,h=(U,W,q=e)=>{let et=new ne(U,W);return et.castShadow=et.receiveShadow=!0,q.add(et),et},u=ge(n,[-150,-156,-140,150,160,152],l,{pinta:(U,W,q)=>{let et=Math.abs(U),nt=Math.exp(-(((et-62)/30)**2+((W+36)/24)**2))*(q>0)*(c?.3:.17),ot=Math.exp(-((U/20)**2+((W+24)/16)**2))*(q>90)*.16,ct=et>112?.12:0,ht=oe(s,r,nt+ot+ct);return i.barbaFeita&&(ht=oe(ht,ft("#2a1a18"),.16*Lt(-30,-62,W)*(q>0)*Lt(110,80,et))),ht}}),m=h(u,t.pele),g=u.attributes.position.array.slice(),x=new Float32Array(g.length/3),p=new Float32Array(x.length);for(let U=0;U<x.length;U++){let W=g[U*3],q=g[U*3+1],et=g[U*3+2];x[U]=Lt(mr+2,mr-34,q)*Lt(-30,40,et),p[U]=Math.exp(-(((Math.abs(W)-66)/34)**2+((q+48)/34)**2))*Lt(-20,30,et)}let f=45,M=54,A=new Float32Array(f*M);for(let U=0;U<M;U++)for(let W=0;W<f;W++){let q=150,et=-110+W*5,nt=-140+U*5;for(let ot=0;ot<40&&q>-20;ot++){let ct=n(et,nt,q);if(ct<.4)break;q-=Math.max(ct*.8,.5)}A[U*f+W]=q}let y=(U,W)=>{let q=qt((U+110)/5,0,f-1.001),et=qt((W+140)/5,0,M-1.001),nt=q|0,ot=et|0,ct=q-nt,ht=et-ot;return Ft(Ft(A[ot*f+nt],A[ot*f+nt+1],ct),Ft(A[(ot+1)*f+nt],A[(ot+1)*f+nt+1],ct),ht)},C=i.olhoR||34,T=47,_=8,E=y(T,_)-C+13.5,V=[-1,1].map(U=>{let W=new re;W.position.set(U*T,_,E),e.add(W);let q=new rn(C,28,20),et=(vt,St)=>{let Xt=vt.attributes.position.count,Tt=new Float32Array(Xt*3);for(let Ut=0;Ut<Xt;Ut++)Tt.set(typeof St=="function"?St(vt.attributes.position.getZ(Ut)):St,Ut*3);return vt.setAttribute("color",new Ye(Tt,3)),vt};h(et(q,ft("#fbf5ea")),t.olho,W).castShadow=!1;let nt=new re;W.add(nt);let ot=(vt,St,Xt,Tt=26)=>{let Ut=new rn(vt,Tt,8,0,ae,0,St);Ut.rotateX(he/2);let Ht=h(et(Ut,Xt),t.olho,nt);return Ht.castShadow=!1,Ht},ct=ft(i.iris||"#4a2614");ot(C+.5,.5,oe(ct,[0,0,0],.55)),ot(C+.8,.43,vt=>oe(oe(ct,ft("#8a5226"),.35),ct,Lt(C*.9,C*.99,vt))),ot(C+1.1,.235,[.03,.015,.012]);let ht=(vt,St,Xt)=>{let Tt=et(new rn(Xt,10,8),[1,1,1]),Ut=new ne(Tt,t.luzinha),Ht=xt.e(xt.n([vt,St,1]),C+.8);Ut.position.set(...Ht),Ut.scale.z=.2,Ut.lookAt(Ut.position.clone().multiplyScalar(2)),W.add(Ut)};ht(-.24,.3,5.4),ht(.2,-.24,2.4);let gt=vt=>{let St=new re;W.add(St);let Xt=new rn(C+2.2,30,12,0,ae,0,he/2);h(et(Xt,oe(s,vt?ft("#5a2418"):r,vt?.16:.06)),t.pele2,St);let Tt=new xs(C+2,vt?c?2.7:2.1:1.3,8,40,he);if(Tt.rotateX(he/2),h(et(Tt,vt?oe(ft("#1a0c08"),s,c?.02:.18):oe(s,ft("#5a2418"),.35)),t.pele,St),vt&&c){let Ut=new Ue(t.pele,{nu:6,nv:6,raio:Ht=>2.9*(1-Ht*.8),pinta:()=>ft("#140a07")});Ut.segue(qe([[U*(C*.93),0,8],[U*(C+6),2,5],[U*(C+13),8,0]],3)),St.add(Ut.malha)}return St};return{o:W,ir:nt,cima:gt(1),baixo:gt(0),s:U}}),B=i.velho?ft(i.corSob||"#e4ddd2"):oe(o,ft("#1a0e0a"),.35),F=[-1,1].map(U=>{let W=new Ue(t.fosco,{nu:12,nv:8,raio:q=>(c?5:6.6)*(.55+.45*Math.sin(he*qt(.12+q*.88)))*(1-.35*q),pinta:()=>B});return e.add(W.malha),{t:W,s:U}}),P=oe(s,ft(i.batom||"#8c2f2b"),i.batom?.72:c?.46:.3),S=c?6.2:4.8,w=new fn(t.dentro,22,6,()=>ft("#3b0f10")),R=new fn(t.olho,20,2,()=>ft("#fffaf0")),L=new fn(t.dentro,14,3,()=>ft("#c2564e")),O=new Ue(t.labio,{nu:20,nv:8,raio:U=>S*(.35+.65*Math.pow(Math.sin(he*qt(U,.02,.98)),.6)),pinta:()=>P}),k=new Ue(t.labio,{nu:20,nv:8,raio:U=>S*1.14*(.3+.7*Math.pow(Math.sin(he*qt(U,.02,.98)),.7)),pinta:()=>oe(P,ft("#d98478"),.1)});[w,R,L].forEach(U=>{U.malha.castShadow=!1,e.add(U.malha)}),e.add(O.malha,k.malha);let N=null;if(i.barba==="bigode"||i.barba==="cavanhaque"||i.barba==="cheia"){let U=i.barba==="bigode"?1:i.barba==="cheia"?1.9:.85;N=[-1,1].map(W=>{let q=new Ue(t.fosco,{nu:12,nv:8,raio:et=>U*7.4*Math.pow(1-et,.55)*(.72+.5*Math.sin(he*et))+1.1,pinta:()=>i.barba==="cheia"?oe(o,[1,1,1],.12):o});return e.add(q.malha),{t:q,s:W}})}if(i.barba==="cavanhaque"){let U=ge((W,q,et)=>me(n(W,q,et)-8-2*(1-1.8*Xi(W/9,q/9,et/9)),de(W,q,et,0,-114,74,27,33,60),8),[-50,-164,10,50,-70,130],3.6,{pinta:()=>o});h(U,t.cabelo)}if(i.barba==="cheia"){let U=ge((W,q,et)=>{let nt=5*(1.1-1.9*Xi(W/15,q/15,et/15)),ot=me(n(W,q,et)-10-nt,(q-Yi(cg,W,et))*.8,8);return ot=$t(ot,me(de(W,q,et,0,-124,38,74,58,56)-nt,q+92,10),18),En(ot,de(W,q,et,0,-63,108,33,13,40),7)},[-150,-205,-60,150,20,150],4.8,{pinta:()=>o});h(U,t.cabelo)}if(i.cabelo&&Eo[i.cabelo]){let[U,W,q]=Eo[i.cabelo](n,i.cabelo==="pano"?ft(i.corP||"#fbf6ea"):o),et=U;i.chapeu&&(et=(nt,ot,ct)=>me(U(nt,ot,ct),ot-96,12)),h(ge(et,lg,W,{pinta:()=>q,ao:12}),i.cabelo==="pano"?t.pano:t.cabelo)}let z=null;if(i.chapeu){let U=sl[i.chapeu],[W,q]=U.tira,et=ft({panama:"#fbf5e6",cartola:"#1c1717",palha:"#dcb45c"}[i.chapeu]),nt=ft(i.fita||{panama:"#c01d1a",cartola:"#c01d1a",palha:"#8a5a2c"}[i.chapeu]);z=new re,h(ge(U.f,U.b,U.h,{pinta:()=>et,ao:14}),i.chapeu==="cartola"?t.feltro:t.pano,z);{let ot=new fn(t.pano,72,6,()=>nt,!0);ot.forma((ht,gt)=>{let vt=-ht*ae,St=Ft(W,q,gt),Xt=U.af(qt((St-U.y0)/(U.y1-U.y0)))*1,Tt=gt<.01||gt>.99?.6:4.4;return[Math.sin(vt)*(U.a*Xt+Tt),St,Math.cos(vt)*(U.c*Xt+Tt)]}),z.add(ot.malha);let ct=ge((ht,gt,vt)=>de(ht,gt,vt,U.a*U.af(.25)+4,(W+q)/2,0,8,(q-W)*.52,19)-1.2*Math.sin(vt*.5),[U.a*.8,W-14,-30,U.a+26,q+14,30],3.6,{pinta:()=>oe(nt,[0,0,0],.12)});h(ct,t.pano,z)}z.rotation.x=-.07,e.add(z)}if(i.brinco&&[-1,1].forEach(U=>{let W=new rn(8.5,14,10),q=new ne(W,t.ouro);q.position.set(U*124,-46,-2),q.castShadow=!0,e.add(q)}),i.tiara){let U=ft(i.tiara),W=oe(U,[0,0,0],.28),q=new fn(t.pano2,72,6,(et,nt)=>nt<.12||nt>.88?W:U);q.forma((et,nt)=>{let ot=(et*2-1)*1.9,ct=Ft(-14,34,nt),ht=Math.sqrt(Math.max(.05,1-((ct+48)/134)**2)),gt=16-(nt<.01||nt>.99?9:0)-46*Lt(1.05,1.75,Math.abs(ot));return[Math.sin(ot)*(150*ht+gt),60+Math.cos(ot)*(124*ht+gt),ct]}),e.add(q.malha)}if(i.rosa){let U=ft(i.rosa),W=oe(U,[0,0,0],.5),q=new re,et=(ot,ct)=>Math.sin(Math.hypot(ot,ct)*.44-Math.atan2(ct,ot)),nt=ge((ot,ct,ht)=>{let gt=Math.atan2(ct,ot),vt=Math.hypot(ot,ct),St=36+3.2*Math.cos(gt*5+.4);return de(ot,ct,ht,0,0,0,St,St,21)-2.6*et(ot,ct)*Lt(2,12,vt)},[-46,-46,-26,46,46,30],2.7,{pinta:(ot,ct)=>oe(W,U,Lt(-.9,.35,et(ot,ct))),ao:10});h(nt,t.pano,q),[[-34,-22,.7],[30,-30,-.7]].forEach(([ot,ct,ht])=>{let gt=h(ge((vt,St,Xt)=>de(vt,St,Xt,0,0,0,26,12,5)-1.2*Math.sin(vt*.5),[-30,-16,-9,30,16,9],3,{pinta:()=>ft("#3f7a3c")}),t.pano,q);gt.position.set(ot,ct,-8),gt.rotation.z=ht}),q.position.set(97,74,50),q.rotation.set(-.3,.8,.1),e.add(q)}if(i.ade){let U=ft(i.ade),W=oe(U,[0,0,0],.45),q=i.cabelo&&Eo[i.cabelo]?Eo[i.cabelo](n,o)[0]:n,et=(Tt,Ut,Ht)=>Math.min(n(Tt,Ut,Ht),q(Tt,Ut,Ht)),nt=(Tt,Ut)=>{let Ht=Math.sin(Tt),ue=Math.cos(Tt),Kt=270;for(;Kt>70&&et(Ht*Kt,Ut,ue*Kt)>0;)Kt-=4;return Kt+5},ot=1.18,ct=64,ht=9,gt=[];for(let Tt=0;Tt<=ct;Tt++)gt.push(nt((Tt/ct*2-1)*ot,74));let vt=Tt=>{let Ut=qt(Tt)*ct,Ht=Math.min(ct-1,Ut|0);return Ft(gt[Ht],gt[Ht+1],Ut-Ht)},St=Tt=>{let Ut=Math.abs((Tt*7+0)%1-.5)*2;return(34+58*Math.sin(he*Tt))*Math.pow(1-Ut,.85)},Xt=new fn(t.pano2,ct,ht,(Tt,Ut)=>Ut<.34?oe(U,W,.25+.35*Math.abs(Math.sin(Tt*he*28))):U);Xt.forma((Tt,Ut)=>{let Ht=(Tt*2-1)*ot,ue=Ut<.34?Ft(60,96,Ut/.34):96+St(Tt)*(Ut-.34)/.66,Kt=vt(Tt)+3+(Ut-.34>0?10*(Ut-.34):0);return[Math.sin(Ht)*Kt,ue,Math.cos(Ht)*Kt]}),e.add(Xt.malha),[62,95].forEach(Tt=>{let Ut=new Ue(t.metal,{nu:48,nv:7,raio:()=>5.2,pinta:()=>U}),Ht=[];for(let ue=0;ue<=24;ue++){let Kt=(ue/12-1)*ot;Ht.push([Math.sin(Kt)*(vt(ue/24)+5),Tt,Math.cos(Kt)*(vt(ue/24)+5)])}Ut.segue(qe(Ht,8),[0,1,0]),e.add(Ut.malha)});for(let Tt=0;Tt<13;Tt++){let Ut=(Tt/6-1)*.7,Ht=Math.sin(Ut)*(vt(.5+Ut/ot/2)+4),ue=[],Kt=9,be=-52-26*Math.cos(Ut*1.6);for(let Me=0;Me<=Kt;Me++){let D=Ft(58,be,Me/Kt),Wt=Ht*(1-.1*Me/Kt);ue.push([Wt,D,Math.max(y(qt(Wt,-112,112),D)+13,Math.cos(Ut)*vt(.5+Ut/ot/2)-16*Me/Kt)])}let Se=new Ue(t.metal,{nu:84,nv:6,raio:Me=>1.6+3.6*Math.abs(Math.sin(Me*he*13)),pinta:Me=>oe(U,ft("#fff6dc"),.35)});Se.segue(qe(ue,6),[0,0,1]),e.add(Se.malha)}}if(i.oculos){let U=t.armacao;[-1,1].forEach(q=>{let et=new ne(new xs(38,3,8,36),U);et.position.set(q*49,4,E+C+9),et.rotation.y=q*.16,et.castShadow=!0,e.add(et);let nt=new Ue(U,{nu:6,nv:6,raio:()=>2.8,pinta:()=>[1,1,1]});nt.segue(qe([[q*86,8,E+C+2],[q*112,8,40],[q*122,10,-10]],6)),e.add(nt.malha)});let W=new Ue(U,{nu:6,nv:6,raio:()=>2.8,pinta:()=>[1,1,1]});W.segue(qe([[-13,8,E+C+12],[0,13,E+C+14],[13,8,E+C+12]],4)),e.add(W.malha)}let Y=-1,j=0,dt=({olhar:U=[0,0],olho:W=[1,1],pal:q=0,sob:et=[0,0,0],boca:nt=[1.08,.34,0,0,0],incha:ot=0})=>{V.forEach(({ir:pt,cima:st,baixo:kt},Rt)=>{pt.rotation.set(-U[1]*.36,U[0]*.5,0);let Ot=W[Rt]*(i.olhoAberto||1),I=qt(Ot),v=Ft(-.5,.4,I)+Math.max(0,Ot-1)*.75+U[1]*.12*I-q*.12*I,X=Ft(-.5,-.62,I)-Math.max(0,Ot-1)*.35+q*.46*I;st.rotation.x=-v,kt.rotation.x=he-X}),F.forEach(({t:pt,s:st})=>{let[kt,Rt,Ot]=et,I=(v,X)=>[st*v,X,y(st*v,X)+5.2];pt.segue(qe([I(20,50+kt*11+Rt*10),I(47,58.5+kt*12+Rt*2+Ot*5),I(77,48+kt*9-Rt*7)],10),[0,0,1])});let[ct,ht,gt,vt,St]=nt,Xt=33*ct*(1-.5*vt),Tt=mr+12*ht*(1-.3*gt),Ut=mr-6*ht+gt*5,Ht=Ut-gt*(36+10*vt)*(1-.1*St),ue=2+1.2*gt,Kt=pt=>Ft(Tt,Ut,1-Math.abs(pt)**2.2),be=pt=>Ft(Tt,Ht,1-Math.abs(pt)**ue),Se=pt=>Xt*pt*(1+.1*vt*(1-pt*pt)),Me=(pt,st,kt)=>y(pt,st)+kt;w.forma((pt,st)=>{let kt=pt*2-1,Rt=Se(kt),Ot=Ft(Kt(kt)+1.5,be(kt)-1.5,st);return[Rt,Ot,Me(Rt,Ot,1.2)]}),R.malha.visible=St>.02&&gt>.04,R.malha.visible&&R.forma((pt,st)=>{let kt=(pt*2-1)*.9,Rt=Se(kt),Ot=Kt(kt)-be(kt),I=Kt(kt)+1-st*Math.min(15,Ot*.62+1)*St;return[Rt,I,Me(Rt,I,2.6)]}),L.malha.visible=gt>.22,L.malha.visible&&L.forma((pt,st)=>{let kt=(pt*2-1)*.62,Rt=Se(kt),Ot=be(kt)+1+st*(1-kt*kt*1.6)*gt*15;return[Rt,Ot,Me(Rt,Ot,2)]});let D=(pt,st,kt)=>{let Rt=[];for(let Ot=0;Ot<=12;Ot++){let I=Ot/6-1,v=Se(I),X=pt(I)+st*(1-I*I);Rt.push([v,X,Me(v,X,kt)])}return qe(Rt,3)};O.segue(D(Kt,S*.62,1.6),[0,0,1]),k.segue(D(be,-S*.72,1.9),[0,0,1]),N&&N.forEach(({t:pt,s:st})=>{let kt=(I,v,X=5)=>[st*I,v,y(st*I,v)+X],Rt=Tt-mr,Ot=i.barba==="bigode";pt.segue(qe(Ot?[kt(1,-45+gt*2),kt(18,-49+gt*2+Rt*.2),kt(34+3*ht,-50+Rt*.6),kt(43+4*ht,-42+Rt*.7,4)]:[kt(1,-43+gt*2),kt(20,-48+gt*2+Rt*.2),kt((i.barba==="cheia"?42:36)+3*ht,-60+Rt*.6),kt((i.barba==="cheia"?54:41)+3*ht,-80+Rt*.4,4)],7),[0,0,1])});let Wt=Math.round(gt*40)/40,Jt=Math.round(ot*40)/40;if(Wt!==Y||Jt!==j){Y=Wt,j=Jt;let pt=u.attributes.position.array;for(let st=0;st<x.length;st++)pt[st*3]=g[st*3]+Math.sign(g[st*3])*p[st]*Jt*34,pt[st*3+1]=g[st*3+1]-x[st]*Wt*11,pt[st*3+2]=g[st*3+2]+p[st]*Jt*22;u.attributes.position.needsUpdate=!0}};return dt({}),{G:e,rosto:dt,ch:z,zF:y}}var Zi={solta:[.26,.32,.38,.44,.1,.35,.3,.8],aberta:[.02,.03,.05,.08,.55,.95,.02,.6],reta:[.03,.03,.03,.04,.02,.18,.12,.6],punho:[.96,1,1,1,0,.1,.95,1],aponta:[.02,.95,1,1,0,.15,.9,1],segura:[.66,.68,.7,.72,.05,.45,.62,1],pinca:[.58,.62,.8,.9,.04,.45,.6,.9],concha:[.22,.22,.24,.28,.06,.45,.22,1],paz:[.02,.02,.98,1,.6,.1,.9,1],tres:[.02,.02,.04,1,.55,.1,.92,1],apoia:[.14,.16,.18,.22,.3,.7,.1,.9],abraca:[.2,.22,.25,.3,.25,.6,.15,.9]},pu=[[20,50,42,10.4],[7,54,47,10.6],[-6.5,52,43,10.2],[-19,46,34,9.2]],Co=class{constructor(t,e,n){this.G=new re,this.k=-n;let s=-n,r=ft(e),a=oe(r,ft("#e8a884"),.22),o=oe(r,ft("#f3c6ae"),.45),c=(g,x,p)=>oe(r,a,qt(p/9)),l=(g,x,p)=>{let f=g*s,M=de(f,x,p,-1,29,0,28.5,31,14.5);return M=$t(M,de(f,x,p,-1,45,-1,26,16,12.5),12),M=$t(M,Ie(f,x,p,8,12,3,27,30,5,13,10.5),12),M=$t(M,de(f,x,p,-15,20,5,12,20,10),9),$t(M,Ie(f,x,p,0,-16,0,0,8,0,17,17),12)},h=new ne(ge(l,[-44,-36,-24,44,68,26],3.4,{pinta:c,ao:9,uvR:60}),t.pele);h.castShadow=h.receiveShadow=!0,this.G.add(h);let d=(g,x)=>{let p=new Ue(t.pele,{nu:x,nv:9,raio:f=>g*(1.03-.1*f+.05*Math.cos(f*he*4)*(1-f)),pinta:()=>r});return this.G.add(p.malha),p};this.d=pu.map(([,,,g])=>d(g,11)),this.p=d(11.6,9);let u=new rn(1,10,8),m=new Float32Array(u.attributes.position.count*3);for(let g=0;g<m.length;g+=3)m.set(o,g);u.setAttribute("color",new Ye(m,3)),this.u=[0,1,2,3,4].map(g=>{let x=new ne(u,t.pele2);return this.G.add(x),x}),this.forma(Zi.solta)}forma(t){let e=this.k,n=t[4];pu.forEach(([f,M,A,y],C)=>{let T=qt(t[C],-.12,1.05),_=(f-1)/22*n*.42,E=T*1.42,V=E+T*1.62*t[7],B=V+T*1*t[7],F=A*.42,P=A*.33,S=A*.27,w=[[f*.92,M-16,0],[f,M,-1]],R=(L,O)=>{let k=w[w.length-1],N=Math.cos(L)*O;w.push([k[0]+Math.sin(_)*N-f*.02*Math.sin(L)*O*.5,k[1]+Math.cos(_)*N,k[2]+Math.sin(L)*O])};R(E,F),R(V,P),R(B,S),this.d[C].segue(qe(w.map(L=>[L[0]*e,L[1],L[2]]),6),[0,-Math.sin(V),Math.cos(V)]),this.unha(C,w[w.length-1],B,_,y)});let s=t[5],r=t[6],a=[19,15,5],o=Ft(.45,1,s)*(1-r*.75),c=Ft(.12,.3,s)+r*.85,l=Ft(.95,.42,s),h=Math.hypot(o,l,c),d=[o/h,l/h,c/h],u=[a[0]+d[0]*24,a[1]+d[1]*24,a[2]+d[2]*22],m=[d[0]-r*1.7,d[1]+.05-r*.12,d[2]+r*.25],g=Math.hypot(...m),x=[u[0]+m[0]/g*25,u[1]+m[1]/g*25,u[2]+m[2]/g*25];this.p.segue(qe([[10,2,2],a,u,x].map(f=>[f[0]*e,f[1],f[2]]),6),[0,.2,1]);let p=this.u[4];p.position.set((x[0]+m[0]/g*6)*e,x[1]+m[1]/g*6,x[2]+m[2]/g*6-7),p.scale.set(6.4,7.6,3.6),p.rotation.set(0,0,-Math.atan2(m[0]*e,m[1]))}unha(t,e,n,s,r){let a=this.u[t],o=this.k,c=Math.sin(n),l=-Math.cos(n);a.position.set((e[0]+Math.sin(s)*2)*o,e[1]+Math.cos(n)*3+c*r*.66,e[2]+Math.sin(n)*3+l*r*.66),a.scale.set(r*.6,r*.74,r*.42),a.rotation.set(n,0,-s*o)}};var vn=i=>new J(...i),Ro=(i,t,e)=>new Be().setFromEuler(new cn(i,t,e,"YXZ")),Ci=i=>[i.x,i.y,i.z],mu=(i,t)=>{if(t<=i[0][0])return i[0][1];for(let e=1;e<i.length;e++)if(t<=i[e][0]){let[n,s]=i[e-1],[r,a]=i[e],o=i[e-2]||i[e-1],c=i[e+1]||i[e],l=(t-n)/(r-n),h=(a-o[1])/(r-o[0]||1)*(r-n),d=(c[1]-s)/(c[0]-n||1)*(r-n),u=l*l,m=u*l;return(2*m-3*u+1)*s+(m-2*u+l)*h+(-2*m+3*u)*a+(m-u)*d}return i[i.length-1][1]},Ji={q:290,cint:365,peito:480,omb:535,pesc:588,cab:735};function hg(i){let t=i.mulher,e=i.larg||1,n=i.barriga||0,s=t?[[215,92],[275,97],[325,85],[368,75],[430,80],[485,86],[530,84],[566,54],[600,38]]:[[215,86],[275,90],[325,87],[370,87],[430,91],[485,97],[530,94],[566,60],[600,40]],r=t?[[215,70],[275,75],[325,66],[368,60],[430,64],[485,66],[530,56],[566,42],[600,36]]:[[215,64],[275,68],[325,66],[370,66],[430,68],[485,70],[530,60],[566,46],[600,38]];return(a,o,c)=>{let l=mu(s,o)*e,h=mu(r,o)*(e*.5+.5),d=a/l,u=(c+4*Lt(420,560,o))/h,m=(Math.pow(Math.pow(Math.abs(d),2.25)+Math.pow(Math.abs(u),2.25),1/2.25)-1)*Math.min(l,h);return m=$t(m,jn(Math.abs(a),o,c,86*e,528,-5,34),26),t&&(m=$t(m,de(Math.abs(a),o,c,33*e,466,36*e,35,35,34),24)),n&&(m=$t(m,de(a,o,c,0,378,20,84*e+n*8,74+n*10,64+n*16),40)),m}}var As=class{constructor(t){this.m=t;let e=t.geometry;this.P=e.attributes.position.array.slice(),this.N=e.attributes.normal.array.slice(),t.frustumCulled=!1}move(t){let e=this.P,n=this.N,s=this.m.geometry.attributes.position.array,r=this.m.geometry.attributes.normal.array,{K:a,y0:o,h:c,n:l}=t;for(let h=0;h<e.length;h+=3){let d=e[h],u=e[h+1],m=e[h+2],g=qt((u-o)/c,0,l-1.001),x=g|0,p=g-x,f=a[x],M=a[x+1],A=u-(o+g*c),y=O=>f[O]+(M[O]-f[O])*p,C=y(3),T=y(4),_=y(5),E=y(6),V=y(7),B=y(8),F=y(9),P=y(10),S=y(11);s[h]=y(0)+d*C+A*E+m*F,s[h+1]=y(1)+d*T+A*V+m*P,s[h+2]=y(2)+d*_+A*B+m*S;let w=n[h],R=n[h+1],L=n[h+2];r[h]=w*C+R*E+L*F,r[h+1]=w*T+R*V+L*P,r[h+2]=w*_+R*B+L*S}this.m.geometry.attributes.position.needsUpdate=this.m.geometry.attributes.normal.needsUpdate=!0}},Io=class{constructor(t,e){this.d=t,this.M=e;let n=this.G=new re,s=this.dob=[],r=ft(t.pele),a=t.larg||1,o=!!t.mulher,c=(P,S)=>{let w=new ne(P,S);return w.castShadow=w.receiveShadow=!0,n.add(w),w},l=(P,S,w,R,L=e.pano,O={})=>{let k=c(ge(P,S,w,{pinta:typeof R=="function"?R:()=>R,ao:16,uvR:90,...O}),L);return s.push(new As(k)),k},h=hg(t),d=(P,S,w,R=1)=>1.5*R*Pe(P/22,S/15+3,w/22),u=[-150,205,-120,150,620,130],m=(P,S,w,R,L=10)=>me(me(P,S-R,L),w-S,L),g=(P,S,w,R,L=5)=>(O,k,N)=>N<-6?40:me(P(O,k,N)-w-R,S(O,k)*.8,L);this.pesc=new Ue(e.pele,{nu:8,nv:16,raio:()=>o?31:36,pinta:()=>oe(r,ft("#2a120a"),.1)}),n.add(this.pesc.malha),l((P,S,w)=>m(h(P,S,w)+1,S,500,598,12),[-125,490,-80,125,612,90],5.4,r,e.pele);let x=ft(t.calca||"#3f5a8a"),p=t.saia;if(this.saia=null,!p)l((P,S,w)=>{let R=m(h(P,S,w)-1.5-d(P,S,w),S,247,t.cintura||352,20);return $t(R,Ie(Math.abs(P),S,w,42*a,272,0,42*a,254,0,38*a,36*a),16)},[-130,196,-100,130,370,110],5.6,x);else{l((S,w,R)=>m(h(S,w,R)-2,w,300,375,12),[-120,285,-100,120,385,100],6,ft(t.corS||t.cor));let P=ft(t.corS||t.cor);if(this.saia=new fn(e.pano2,84,16,()=>P,!0),n.add(this.saia.malha),t.barra){let S=ft(t.barra);this.barra=new fn(e.pano2,t.renda?168:84,4,()=>S,!0),n.add(this.barra.malha)}}let f=ft(t.cor),M=ft(t.cor2||t.cor),A=t.roupa||"camiseta",y=(P,S,w,R,L=5.5)=>P.forEach(O=>{let k=130;for(let Y=0;Y<60;Y++){let j=h(S,O,k)-w;if(j<.3)break;k-=j*.8}let N=new rn(L,12,8);N.scale(1,1,.55),N.translate(S,O,k);let z=new Float32Array(N.attributes.position.count*3);for(let Y=0;Y<z.length;Y+=3)z.set(R,Y);N.setAttribute("color",new Ye(z,3)),s.push(new As(c(N,e.pano)))}),C=(P,S=6,w=22)=>l((R,L,O)=>{let k=L-585-O*.16,N=Math.hypot(Math.max(Math.abs(k)-9,0),Math.hypot(R/1.05,O+2)-42)-S;return En(N,Math.max(Math.abs(R)-w*qt((598-L)/34+.45),-O),6)},[-70,556,-70,70,618,70],4,P);if(this.manga={longa:[0,.9],curta:[0,.4],bufa:[0,.36],media:[0,.58],nada:null}[t.manga||(A==="camiseta"?"curta":"longa")],A==="camiseta"||A==="bata"||A==="camisa"){let P=A==="bata"?t.hem||236:t.dentro?338:262,S=(w,R,L)=>R-(L>0?Ft(578,t.decote||560,Lt(34,0,Math.abs(w))*Lt(0,40,L)):584);l((w,R,L)=>{let O=m(h(w,R,L)-6-(A==="bata"?5*Lt(420,250,R):2.5*Lt(340,270,R))-d(w,R,L,1.3),R,P,620,8);return A!=="camisa"?O=me(O,S(w,R,L)*.8,7):O=me(O,R-586,8),O},u,5.2,f),(A==="camiseta"||A==="bata")&&l((w,R,L)=>{let O=Math.abs(S(w,R,L)*.8+1)-5.4;return me(Math.hypot(Math.max(O,0),Math.max(Math.abs(h(w,R,L)-6)-2.5,0))-2.6,502-R,8)},[-90,520,-90,90,604,100],4,t.golaC?ft(t.golaC):oe(f,[0,0,0],.12)),A==="camisa"&&(C(f),l(g(h,(w,R)=>Math.max(Math.abs(w)-7,R-582,P-R),6.5,2.4,3),[-14,P-4,-4,14,590,130],3.8,oe(f,[0,0,0],.05)),y([560,522,484,446,408,370,332].filter(w=>w>P+16),0,10,ft(t.botao||"#e8dcc4"),4.6),t.bolso!==0&&l(g(h,(w,R)=>Math.max(Math.abs(w-46)-20,Math.abs(R-478)-22-(R<478?-Math.abs(w-46)*.25:0)),6.5,3.2,4),[18,446,0,74,508,110],4,oe(f,[0,0,0],.05))),A==="bata"&&t.renda&&l(g(h,(w,R)=>Math.max(Math.abs(w)-26-3*Math.sin(R*.42),R-566,P+90-R),7,2.6,3),[-40,P+80,-4,40,575,130],3.8,oe(f,[1,1,1],.5))}if(A==="vestido"){let P=t.decote||540,S=(w,R,L)=>R-(L>0?Ft(576,P,Lt(52,0,Math.abs(w))*Lt(0,36,L)):572);l((w,R,L)=>me(m(h(w,R,L)-6-d(w,R,L),R,352,600,10),S(w,R,L)*.8,7),u,5.2,f),l((w,R,L)=>{let O=S(w,R,L)*.8+3,k=Math.atan2(w,L),N=Math.hypot(Math.max(Math.abs(O)-8-2.4*Math.sin(k*22),0),Math.max(Math.abs(h(w,R,L)-8.5)-1.6,0))-2.8;return me(N,492-R,8)},[-120,490,-90,120,604,110],4,t.gola2?ft(t.gola2):oe(f,[1,1,1],.5)),l((w,R,L)=>{let O=h(w,R,L)-7;return Math.hypot(Math.max(O,0),Math.max(Math.abs(R-364-3*Math.sin(w*.04))-10,0))-4.2},[-110,338,-90,110,392,96],4.4,M)}if(A==="terno"||A==="colete"||A==="jaleco"){let P=ft(t.camisaC||"#fffaf0"),S=A==="colete";l((k,N,z)=>m(h(k,N,z)-3,N,400,590,10),[-125,392,-90,125,604,100],5.4,P),C(P,5.4,15);let w=(k,N)=>k>404?Ft(3,37,Lt(404,575,k)):Ft(3,A==="jaleco"?16:22,Lt(404,240,k)),R=ft(t.colete||t.cor);if(!S&&t.colete&&l((k,N,z)=>En(m(h(k,N,z)-6-d(k,N,z,.5),N,318,566,9),Math.max(Math.abs(k)-Ft(0,30,Lt(462,566,N)),466-N,-z),5),[-125,308,-90,125,580,110],5,R),t.colete&&y([446,414,382,350],0,8.5,ft(t.botao||"#c79a3c"),5),t.gravata==="borboleta")l(g(h,(k,N)=>Math.max(Math.abs(N-572)-(4+Math.abs(k)*.42),Math.abs(k)-27),8,7,5),[-36,548,0,36,598,120],3.6,ft(t.gravC||"#17110f"));else if(t.gravata){let k=ft(t.gravata);l(g(h,(N,z)=>Math.max(Math.abs(N)-Ft(9.5,17,Lt(560,440,z)),z-566,(t.colete?420:392)-z+Math.abs(N)*.9),5,5,5),[-28,380,0,28,574,120],3.8,k),l(g(h,(N,z)=>Math.max(Math.abs(N)-Ft(9,14,Lt(558,584,z)),Math.abs(z-570)-13),8,8,6),[-24,546,0,24,594,120],3.6,oe(k,[0,0,0],.1))}let L=t.hem||(A==="jaleco"?150:S?300:238);if(l((k,N,z)=>{let Y=S?0:Lt(330,L,N)*(A==="jaleco"?16:11),j=m(h(k,Math.max(N,216),z)-(S?7:11)-Y-d(k,N,z,1.4),N,L,600,10);return j=me(j,N-(z>0?590:584),8),En(j,Math.max(Math.abs(k+(S?0:2))-w(N,z),-z-8),7)},[-150,L-14,-125,150,610,135],5.2,f),!S){let k=(z,Y)=>{let j=Math.abs(z+2),dt=w(Y),U=Ft(2,30,Lt(410,510,Y))*Lt(588,556,Y)+6,W=Math.max(518-Y-(j-dt)*.55,Y-530-(j-dt)*.1);return Math.max(j-dt-U,dt-1-j,412-Y,Y-586,-W-0>0&&j>dt+15?6+Math.min(0,W)*0:-9)},N=t.lapela?ft(t.lapela):oe(f,[0,0,0],.06);l(g(h,k,12.5,4.6,5),[-86,400,-6,86,594,130],3.8,N,(t.lapela,e.pano)),y(t.botoes||[392,356],1,14.5,ft(t.botao||ug(t.cor)),5.6),[-1,1].forEach(z=>l(g(h,(Y,j)=>Math.max(Math.abs(Y-z*56)-24,Math.abs(j-322+z*(Y-z*56)*.1)-6.5),17,3.6,4),[z*56-34,304,-10,z*56+34,342,130],4,oe(f,[0,0,0],.08))),t.lenco&&l(g(h,(z,Y)=>{let j=z-52,dt=Y-494;return Math.max(Math.abs(j)-13,-dt-3,dt-13+Math.abs((j+13)%13-6.5)*1.3)},13,6,4),[32,484,0,72,520,120],3.4,ft(t.lenco))}t.avental&&(l((k,N,z)=>{let Y=h(k,Math.max(N,216),z)-13-Lt(330,170,N)*12;return me(me(me(Math.abs(Y)-3.4,Math.abs(k)-84,7),N-352,7),170-N,8)-0*(z>0?0:9)+(z<0?30:0)},[-100,160,0,100,362,130],4.8,ft(t.avental)),l((k,N,z)=>Math.hypot(Math.max(h(k,N,z)-10,0),Math.max(Math.abs(N-350)-7,0))-4,[-120,334,-100,120,368,110],4.6,ft(t.avental)))}if(t.faixa){let P=ft(t.faixa);l((S,w,R)=>Math.hypot(Math.max(h(S,w,R)-(A==="terno"?13:9),0),Math.max(Math.abs(w-346-4*Math.sin(S*.03+1))-15-2*Math.sin(S*.12),0))-4.5,[-130,318,-110,130,376,118],4.6,P),l((S,w,R)=>{let L=h(S,Math.max(w,216),R)-19-Lt(330,190,w)*10;return me(Math.max(Math.abs(L)-4,-R),Math.max(Math.abs(S-58-(330-w)*.06)-14-Lt(330,190,w)*5,190-w,w-346)*.8,5)},[28,180,0,100,352,140],4.4,oe(P,[0,0,0],.08))}t.cinto&&l((P,S,w)=>Math.hypot(Math.max(h(P,S,w)-4,0),Math.max(Math.abs(S-346)-7,0))-3.4,[-115,332,-95,115,360,100],4.6,ft(t.cinto)),(t.guias||[]).forEach((P,S)=>{let w=Array.isArray(P)?P:[P],R=A==="terno"?14:A==="vestido"?8:9,L=470-S*34,O=46+S*8,k=[];for(let nt=0;nt<O;nt++){let ot=(nt+.5)/O*ae,ct=Math.sin(ot)*(58+S*6)*(1-.25*Math.max(0,-Math.cos(ot))),ht=Lt(-.2,.95,Math.cos(ot)),gt=Ft(586,L,Math.pow(ht,1.25))-Math.abs(Math.sin(ot))**4*-2,vt=Math.cos(ot)>-.25?120:-120,St=Math.sign(vt);for(let Xt=0;Xt<70;Xt++){let Tt=h(ct,gt,vt)-R;if(Tt<.4)break;vt-=St*Math.max(.4,Tt*.7)}Math.abs(vt)<2||k.push([ct,gt,vt,ft(w[nt%w.length])])}let N=[],z=[],Y=[],j=[],dt=[],U=new rn(t.conta||4.6,8,6),W=U.attributes.position.array,q=U.attributes.normal.array,et=U.index.array;k.forEach(([nt,ot,ct,ht])=>{let gt=N.length/3;for(let vt=0;vt<W.length;vt+=3)N.push(W[vt]+nt,W[vt+1]+ot,W[vt+2]+ct),z.push(q[vt],q[vt+1],q[vt+2]),Y.push(...ht),j.push(0,0);for(let vt of et)dt.push(vt+gt)}),s.push(new As(c(pr(N,z,Y,j,dt),e.olho)))});let T=o?21:24,_=this.manga,E=ft(t.mangaC||t.cor),V=(o?27:30)*(t.mangaL||1);this.bra=[-1,1].map(P=>{let S={s:P};if(S.pele=new Ue(e.pele,{nu:20,nv:14,raio:w=>Ft(T+3,T-3.5,w)+1.6*Math.sin(w*he)+(w>.93?-1.5:0),pinta:()=>r}),n.add(S.pele.malha),_){let[w,R]=_,L=t.manga==="bufa",O=t.manga==="media"||A==="bata";S.manga=new Ue(e.pano,{nu:_[1]>.6?26:14,nv:18,de:w,ate:R,capa:[1,.28],raio:(k,N)=>{let z=(k-w)/(R-w),Y=V+5*(1-z)*(1-z);return L?Y+=11*Math.sin(he*qt(z*1.05))**.7-4*z:O?Y+=9*z*z:R>.6?Y+=1.3*Math.sin(k*46+2*Math.cos(N))*Lt(.2,.42,k)*Lt(.75,.52,k)*1.4+(z>.965?1.8:0):Y+=2.5*z,Y+.9*Math.sin(N*3+k*14)},pinta:k=>(k-w)/(R-w)>.93&&t.punhoC?ft(t.punhoC):E}),n.add(S.manga.malha),t.punho&&(S.punho=new Ue(e.pano,{nu:3,nv:16,de:R-.02,ate:R+.045,capa:[0,.25],raio:()=>V-2.5,pinta:()=>ft(t.punho)}),n.add(S.punho.malha))}return S.mao=new Co(e,t.luva||t.pele,P),n.add(S.mao.G),S});let B=!p&&!t.bermuda,F=ft(t.perna||t.pele);if(this.per=[-1,1].map(P=>{let S={s:P},w=(o?35:39)*a;return S.t=new Ue(B?e.pano:e.pele,{nu:24,nv:16,capa:[1,.2],raio:(R,L)=>B?Ft(w+4,32,Lt(0,.7,R))+4*Lt(.75,1,R)+1.4*Math.sin(R*34+2*Math.cos(L+P))*(Lt(.35,.5,R)*Lt(.68,.55,R)+Lt(.82,.95,R)):Ft(w-6,19,Lt(0,.95,R))+3.5*Math.sin(qt((R-.5)/.4)*he),pinta:()=>B?x:F}),n.add(S.t.malha),t.bermuda&&(S.b=new Ue(e.pano,{nu:12,nv:16,ate:.5,capa:[1,.25],raio:R=>w+4+4*R,pinta:()=>x}),n.add(S.b.malha)),S.pe=this.fazPe(P,e,r),n.add(S.pe),S}),t.capa){let P=ft(t.capa),S=ft(t.forro||"#a5181d"),w=t.capaB?ft(t.capaB):null;this.capa=new fn(e.capaF,44,20,(L,O)=>w&&(O>.955||L<.022||L>.978)?w:P),n.add(this.capa.malha);let R=new fn(e.capaT,44,20,()=>S);this.forro=R,R.g.setAttribute("position",this.capa.g.attributes.position),R.g.setAttribute("normal",this.capa.g.attributes.normal),n.add(R.malha),l((L,O,k)=>{let N=Math.atan2(L,k),z=O-Ft(578,602,Lt(.6,2.6,Math.abs(N)))-2,Y=Math.hypot(L*.93,k+6);return Math.max(Math.hypot(Math.max(Math.abs(z)-13*Lt(.42,1.1,Math.abs(N)),0),Math.max(Math.abs(Y-55-z*.35)-1,0))-5.5,.45-Math.abs(N)>0?(.45-Math.abs(N))*60:-9)},[-90,545,-90,90,632,80],4.4,ft(t.golaCapa||t.capa),e.feltro),[-1,1].forEach(L=>{let O=new rn(9,14,10);O.translate(L*36,566,50),s.push(new As(c(O,e.ouro)))})}this.cab=du({mand:o?92:97,...t},e),this.cabP=new re,this.cabP.add(this.cab.G),this.cab.G.position.set(0,122,10),this.cabP.scale.setScalar(t.cabE||1),n.add(this.cabP),this.col={K:[],y0:200,h:18,n:25},this.pose({})}fazPe(t,e,n){let s=this.d,r=new re,a=s.pe||"sapato",o=ft(s.sapato||"#4a2a1a"),c=ft(s.sapato2||s.sapato||"#4a2a1a"),l=ft(s.sola||"#20140f"),h=(m,g,x,p,f)=>{let M=new ne(ge(m,g,x,{pinta:typeof p=="function"?p:()=>p,ao:12,uvR:50}),f);M.castShadow=M.receiveShadow=!0,r.add(M)},d=[-48,-54,-58,48,40,104],u=(m,g,x,p=0)=>{let f=de(m,g,x,t*2,-26,48,34+p,23+p,42+p);return f=$t(f,de(m,g,x,0,-22,-10,28+p,28+p,36+p),22),me(f,-46-g-p,6)};if(a==="descalco"||a==="sandalia")h((m,g,x)=>{let p=de(m,g,x,t*2,-30,34,29,15,40);p=$t(p,de(m,g,x,0,-22,-12,22,25,30),20),p=$t(p,Ie(m,g,x,0,-20,-4,0,20,0,20,19),14);for(let f=0;f<5;f++)p=$t(p,jn(m,g,x,t*(-20+f*11.4),-33,73-f*3.4-(f===0?0:2),f===0?10.5:7.6-f*.2),4);return me(p,-46-g,4)},d,4,n,e.pele),a==="sandalia"&&(h((m,g,x)=>me(de(m,g,x,t*2,-46,26,34,9,60),-54-g,3),d,4.6,l,e.pano),h((m,g,x)=>{let p=$t(de(m,g,x,t*2,-30,34,29,15,40),de(m,g,x,0,-22,-12,22,25,30),20);return me(Math.abs(p-2.5)-2.2,Math.min(Math.abs(x-46+Math.abs(m)*.2)-8,Math.hypot(g+6,(x+4)*.6)-9)*.9,3)+(g<-44?20:0)},d,3.8,o,e.pano));else{let m=(g,x,p)=>a==="tenis"?p>58:p>44-6*Math.cos(g*.09)||p<-26;if(h((g,x,p)=>u(g,x,p),d,4,(g,x,p)=>o,a==="tenis"?e.pano:e.sapato),s.sapato2&&(h((g,x,p)=>me(u(g,x,p,2.4),-(p-46+7*Math.cos(g*.1)),3),d,3.8,c,e.sapato),h((g,x,p)=>me(u(g,x,p,2.4),p+20,3),d,4,c,e.sapato)),h((g,x,p)=>{let f=u(g,x,p,3.5);return me(me(f,x+37-(a==="tenis"?-4:0),3),-48.5-x,3)},d,4,a==="tenis"?ft("#fbf7ee"):l,e.pano),a==="tenis")for(let g=0;g<3;g++)h((x,p,f)=>Ie(x,p,f,-13,-2-g*5.5,20+g*13,13,-2-g*5.5,20+g*13,3.4),[-22,-24,8,22,8,60],3,ft("#fbf7ee"),e.pano)}return r}pose({raiz:t=[0,0,0],giro:e=0,qp:n=[0,0,0],qr:s=[0,0,0],tr:r=[0,0,0],omb:a=[0,0],ombf:o=[0,0],cr:c=[0,0,0],m:l=[null,null],p:h=[null,null],rosto:d={},pano:u={},ar:m=0,vento:g=0}){let x=this.d,p=x.larg||1,f=Ro(...s),M=f.clone().multiply(Ro(...r)),A=this.col,y=vn([n[0],Ji.q+n[1],n[2]]),C=A.K,T=new Be,_=new J,E=[],V=[];{let L=y.clone(),O=new J,k=N=>T.slerpQuaternions(f,M,Lt(312,470,N));for(let N=Ji.q;N<=A.y0+A.h*A.n;N+=2)V.push([N,L.x,L.y,L.z]),O.set(0,1,0).applyQuaternion(k(N)),L.addScaledVector(O,2*(1+m*.012*Lt(380,500,N)));for(let N=0;N<A.n;N++){let z=A.y0+N*A.h,Y;if(z<=Ji.q)O.set(0,1,0).applyQuaternion(f),Y=[y.x+O.x*(z-Ji.q),y.y+O.y*(z-Ji.q),y.z+O.z*(z-Ji.q)];else{let nt=qt(Math.round((z-Ji.q)/2),0,V.length-1);Y=V[nt].slice(1)}k(z);let j=_.set(1,0,0).applyQuaternion(T),dt=[j.x,j.y,j.z],U=_.set(0,1,0).applyQuaternion(T),W=[U.x,U.y,U.z],q=_.set(0,0,1).applyQuaternion(T),et=1+m*.018*Lt(400,480,z)*Lt(580,520,z);C[N]=[...Y,dt[0]*et,dt[1]*et,dt[2]*et,...W,q.x*et,q.y*et,q.z*et]}}let B=(L,O,k)=>{let N=qt((O-A.y0)/A.h,0,A.n-1.001),z=N|0,Y=N-z,j=C[z],dt=C[z+1],U=W=>j[W]+(dt[W]-j[W])*Y;return[0,1,2].map(W=>U(W)+L*U(3+W)+k*U(9+W))};this.naCol=B,this.dob.forEach(L=>L.move(A));let F=B(0,572,-6),P=B(0,606,0);this.pesc.segue(qe([F,B(0,590,-3),xt.m(P,[0,26,2])],8),[0,0,1]),this.cabP.position.set(...P);let S=Ro(...c);this.cabP.quaternion.copy(S),this.cab.rosto(d),this.centroCab=Ci(vn([0,122,10]).applyQuaternion(S).add(vn(P)));let w=M;this.ombros=[],this.bra.forEach((L,O)=>{let k=L.s,N=B(k*(88*p+2),530+a[O]*24,-5+o[O]*20),z=l[O]||{},Y=z.peito||0,j=z.f||Zi.solta,dt=z.p||[k*150,300,40],U=z.d||[k*.12,-1,.12],W=z.n||[-k,0,.1];if(Y>0){let D=B(0,480,0),Wt=Jt=>Ci(vn(Jt).applyQuaternion(M));dt=xt.l(dt,xt.m(D,Wt([dt[0],dt[1]-480,dt[2]])),Y),U=xt.l(U,Wt(U),Y),W=xt.l(W,Wt(W),Y)}if(z.cab>.001){let D=Jt=>Ci(vn(Jt).applyQuaternion(S)),Wt=z.p||dt;dt=xt.l(dt,xt.m(P,D([Wt[0],Wt[1]-606,Wt[2]])),z.cab),U=xt.l(U,D(z.d||U),z.cab),W=xt.l(W,D(z.n||W),z.cab)}U=xt.n(U),W=xt.n(xt.s(W,xt.e(U,xt.p(W,U))));let q=xt.s(dt,xt.e(U,30)),et=122,nt=118,ot=xt.s(q,N),ct=xt.c(ot),ht=(et+nt)*1,gt=N;if(ct>ht){let D=ct-ht;gt=xt.m(N,xt.e(xt.n(ot),Math.min(D,22)));let Wt=xt.s(q,gt);xt.c(Wt)>ht*1.06&&(q=xt.m(gt,xt.e(xt.n(Wt),ht*1.06))),ct=Math.min(xt.c(xt.s(q,gt)),ht*.999)}ct=Math.max(ct,38);let vt=xt.n(xt.s(q,gt)),St=(z.c===void 0?.35:z.c)*he/2,Xt=Ci(vn([k*Math.sin(St),-Math.cos(St),-.42]).applyQuaternion(w)),Tt=xt.s(Xt,xt.e(vt,xt.p(Xt,vt)));Tt=xt.n(Tt);let Ut=qt((et*et+ct*ct-nt*nt)/(2*et*ct),-1,1),Ht=et*Ut,ue=et*Math.sqrt(1-Ut*Ut),Kt=xt.m(xt.m(gt,xt.e(vt,Ht)),xt.e(Tt,ue+2)),be=qe([gt,Kt,q],24);this.ombros[O]={S:gt,E:Kt,W:q},L.pele.segue(be,Tt),L.manga&&L.manga.segue(be,Tt),L.punho&&L.punho.segue(be,Tt);let Se=xt.x(U,W),Me=new Ce().makeBasis(vn(Se),vn(U),vn(W));L.mao.G.position.set(...q),L.mao.G.quaternion.setFromRotationMatrix(Me),L.mao.forma(j),L.W=q,L.palma=xt.m(q,xt.m(xt.e(U,34),xt.e(W,14))),L.d=U,L.n=W,L.x=xt.e(Se,-k)});let R=[];if(this.per.forEach((L,O)=>{let k=L.s,N=xt.m(Ci(vn([k*41*p,-18,0]).applyQuaternion(f)),Ci(y)),z=h[O]||{},Y=z.p||[k*48*p,0,0],j=z.r||[0,k*.22,0],dt=Ro(j[0],j[1],j[2]||0),U=[Math.sin(j[1])*(j[0]>0?58:-34),0,Math.cos(j[1])*(j[0]>0?58:-34)],W=xt.m(xt.m(Y,U),Ci(vn([0,48,j[0]>0?-58:34]).applyQuaternion(dt))),q=114,et=112,nt=xt.s(W,N),ot=qt(xt.c(nt),60,q+et-.3),ct=xt.n(nt),ht=vn([k*(z.j===void 0?.16:z.j),0,1]).applyQuaternion(new Be().slerp(f,.6)),gt=Ci(ht);gt=xt.n(xt.s(gt,xt.e(ct,xt.p(gt,ct))));let vt=qt((q*q+ot*ot-et*et)/(2*q*ot),-1,1),St=xt.m(xt.m(N,xt.e(ct,q*vt)),xt.e(gt,q*Math.sqrt(1-vt*vt))),Xt=x.saia||x.bermuda?0:-14,Tt=xt.m(W,xt.e(xt.n(xt.s(W,St)),-Xt*-1*-1));L.t.segue(qe([N,St,x.saia||x.bermuda?xt.m(W,[0,-10,0]):xt.m(W,[0,-16,0])],22),gt),L.b&&L.b.segue(qe([N,St,W],22),gt),L.pe.position.set(...W),L.pe.quaternion.copy(dt),R.push({H:N,J:St,A:W})}),this.pj=R,this.saia){let L=x.saiaL||250,O=x.roda||150,k=B(0,366,0),N=u.x||0,z=u.z||0,Y=u.g||0,j=u.f||0,dt=new J,U=ot=>R.map(({H:ct,J:ht,A:gt})=>ot>ht[1]?xt.l(ct,ht,qt((ct[1]-ot)/(ct[1]-ht[1]||1))):xt.l(ht,gt,qt((ht[1]-ot)/(ht[1]-gt[1]||1)))),W=x.pregas||9,q=(x.mulher?79:90)*p+3,et=(x.mulher?64:70)*p+3,nt=(ot,ct,ht=0)=>{let gt=ot*ae+Y*ct*ct,vt=366-L*ct,St=Math.pow(ct,.8),Xt=Ft(q,O,St)+(ht||0),Tt=Ft(et,O*.86,St)+(ht||0),Ut=(4+15*ct)*ct*Math.sin(gt*W+1.3*Math.sin(gt*2+j)+j*.7)+g*10*ct*ct*Math.sin(gt*3+j*3),Ht=Math.sin(gt),ue=Math.cos(gt);dt.set(Ht*(Xt+Ut),vt-366+3*ct*Math.cos(gt*W),ue*(Tt+Ut)).applyQuaternion(T.slerpQuaternions(new Be,f,1-.55*ct));let Kt=k[0]+(1-ct*.55)*0+dt.x+N*ct*ct,be=k[1]+dt.y,Se=k[2]+dt.z+z*ct*ct,Me=(pt,st)=>Ht*(pt-k[0]-N*ct*ct)+ue*(st-k[2]-z*ct*ct),D=-1e9,Wt=(pt,st)=>{let kt=Me(pt[0],pt[2])+st;kt>D&&(D=kt)};for(let pt of U(be))Wt(pt,30+12*ct);for(let pt of U(be-15))Wt(pt,27+10*ct);for(let pt of U(be+15))Wt(pt,27+10*ct);for(let{J:pt}of R){let st=Math.abs(be-pt[1]);st<37&&Wt(pt,Math.sqrt(1369-st*st)+2)}D+=ht||0;let Jt=Me(Kt,Se);return D>Jt&&(Kt+=Ht*(D-Jt),Se+=ue*(D-Jt)),[Kt,Math.max(be,6),Se]};this.saia.forma(nt),this.barra&&this.barra.forma((ot,ct)=>nt(ot,(x.renda?.93:.885)+ct*(x.renda?.1+.018*Math.abs(Math.sin(ot*he*42)):.125),[1,5,5,5,1][Math.round(ct*4)]))}if(this.capa){let L=u.cx||0,O=u.cz||0,k=u.g||0,N=u.f||0,z=x.capaA||1.18,Y=new J,j=x.capaL||530,dt=B(0,566,-6);this.capa.forma((U,W)=>{let q=U*2-1,et=he+q*(he-Ft(.8,z,Lt(0,.35,W))),nt=Lt(0,.16,W),ot=Ft(58,112,nt)+Ft(0,74,W),ct=Ft(50,74,nt)+Ft(0,62,W),ht=(2+13*W)*Math.sin(q*17+Math.sin(q*5+N)*1.1+N*.5)*Lt(.05,.4,W),gt=-j*W-14*nt+6*Math.abs(q),vt=1-.75*W;Y.set(Math.sin(et)*(ot+ht),0,Math.cos(et)*(ct+ht)+-8*W).applyQuaternion(T.slerpQuaternions(new Be,M,vt));let St=xt.l(dt,[Ft(dt[0],y.x,.6),0,Ft(dt[2],y.z,.6)],0),Xt=vn([0,gt,0]).applyQuaternion(T.slerpQuaternions(new Be,M,vt*.55*(1-W*.7)));return[St[0]+Y.x+Xt.x+L*W*W,Math.max(dt[1]+Y.y+Xt.y,5+4*Math.sin(q*20)),St[2]+Y.z+Xt.z+O*W*W]}),this.forro.g.attributes.position.needsUpdate=this.forro.g.attributes.normal.needsUpdate=!0}this.G.position.set(t[0],t[1],t[2]),this.G.rotation.y=e}},ug=i=>i;var _r=null,gu=null;function _u(i,t){let e=new Uint8Array(i*i*4);for(let s=0;s<i;s++)for(let r=0;r<i;r++){let a=qt(t(r/i,s/i)*.5+.5)*255|0,o=(s*i+r)*4;e[o]=e[o+1]=e[o+2]=a,e[o+3]=255}let n=new yi(e,i,i);return n.wrapS=n.wrapT=xi,n.magFilter=Ve,n.minFilter=li,n.generateMipmaps=!0,n.needsUpdate=!0,n}var Po=(i,t,e,n)=>{let s=i*Math.PI*2,r=t*Math.PI*2,a=e/6.2832;return Pe(Math.cos(s)*a+n,Math.sin(s)*a+Math.cos(r)*a*.7,Math.sin(r)*a+n*2)};function vu(){_r=_r||_u(256,(e,n)=>Po(e,n,5,3)*.75+Po(e,n,14,9)*.22+Po(e,n,40,21)*.1),gu=gu||_u(128,(e,n)=>Po(e,n,8,5)*.45+.22*Math.sin(e*xu*32)*Math.sin(n*xu*32));let i=e=>new oi({vertexColors:!0,roughness:.6,metalness:0,bumpMap:_r,bumpScale:2.2,side:On,...e}),t={bumpMap:null};return{pele:i({roughness:.56,sheen:.35,sheenRoughness:.6,sheenColor:new se("#ff9a6a"),bumpScale:1.7}),pele2:i({...t,roughness:.58,side:hn}),olho:i({...t,roughness:.16,clearcoat:.6,clearcoatRoughness:.12}),luzinha:new Bi({color:"#ffffff"}),dentro:i({...t,roughness:.5,side:hn}),labio:i({...t,roughness:.38}),cabelo:i({roughness:.72,bumpScale:2.4}),fosco:i({...t,roughness:.95,specularIntensity:.25}),pano:i({roughness:.8,bumpMap:_r,bumpScale:2.6}),pano2:i({roughness:.8,bumpMap:_r,bumpScale:2.6,side:hn,shadowSide:Je}),feltro:i({roughness:.86,bumpScale:2}),sapato:i({roughness:.34,bumpScale:1.2,clearcoat:.35,clearcoatRoughness:.3}),capaF:i({roughness:.8,bumpScale:2.4,side:On}),capaT:i({roughness:.62,bumpScale:2,side:Je,sheen:.4,sheenColor:new se("#ff6a5a")}),metal:i({...t,roughness:.3,metalness:.45}),cera:i({roughness:.42,sheen:.5,sheenColor:new se("#ffd9a0")}),luzcel:new Bi({vertexColors:!0}),ouro:new oi({color:"#e2a93a",roughness:.32,metalness:.55}),armacao:new oi({color:"#2a1a14",roughness:.35})}}var xu=Math.PI*2;var Dt={ela:{mand:93,pele:"#9a5a34",mulher:1,cabelo:"black",corC:"#1d120e",brinco:1,iris:"#4a2614",roupa:"vestido",cor:"#fbf6ea",cor2:"#e0a92e",gola2:"#ffffff",manga:"bufa",saia:1,corS:"#fbf6ea",barra:"#ffffff",renda:1,roda:150,saiaL:238,pe:"sandalia",sapato:"#c08a48",guias:[["#ffffff","#ffffff","#ffffff","#7fc4e0"]]},exu:{mand:95,nar:1.05,quei:1.08,pele:"#784730",cabelo:"curto",corC:"#120c0a",barba:"cavanhaque",chapeu:"cartola",fita:"#b51a1a",iris:"#3a1c10",roupa:"terno",cor:"#1d1819",colete:"#8f1218",camisaC:"#141011",lapela:"#a5181d",botao:"#d9a441",gravata:"#0f0b0b",calca:"#1b1617",pe:"sapato",sapato:"#141010",capa:"#171213",forro:"#b01a1f",golaCapa:"#171213",faixa:"#b51a1a",guias:[["#c01d1a","#141010"]],olhoAberto:.86},ze:{mand:93,nar:1.02,quei:1.1,pele:"#8a5533",cabelo:"curto",corC:"#120c0a",barba:"bigode",barbaFeita:1,chapeu:"panama",fita:"#c01d1a",iris:"#3a1c10",roupa:"terno",cor:"#f8f0de",colete:"#fffaf0",camisaC:"#ffffff",botao:"#e2c48a",gravata:"#c01d1a",lenco:"#c01d1a",punho:"#ffffff",calca:"#f5ecd8",pe:"sapato",sapato:"#fbf6ea",sapato2:"#a81c1a",olhoAberto:.84},eu:{mand:92,nar:.95,pele:"#b57549",cabelo:"curto",corC:"#1c120d",iris:"#4a2a16",roupa:"camisa",cor:"#2f9c98",cor2:"#2f9c98",manga:"media",mangaL:1.05,botao:"#f6ecd6",calca:"#c9a566",pe:"tenis",sapato:"#d9543a",barbaFeita:.5},dona:{mand:95,boch:1.12,pele:"#b06f45",mulher:1,cabelo:"coque",corC:"#2a1810",brinco:1,iris:"#4f2c16",roupa:"camiseta",decote:548,cor:"#2f9a78",dentro:1,manga:"media",saia:1,corS:"#f3e3c4",barra:"#e0803a",roda:146,saiaL:246,pe:"sandalia",sapato:"#8a4a2a"},vovo:{boch:1.15,mand:102,nar:1.05,esc:.93,pele:"#8a5532",mulher:1,velho:1,cabelo:"coque",corC:"#e6e0d6",corS2:1,oculos:1,brinco:1,roupa:"vestido",cor:"#a58ac8",cor2:"#7c62a8",gola2:"#fbf6ea",manga:"media",saia:1,corS:"#a58ac8",barra:"#7c62a8",roda:142,saiaL:250,pe:"sapato",sapato:"#5a3a2a",barriga:.6},velho:{nar:1.18,mand:98,boch:1.1,esc:.95,pele:"#74472b",velho:1,cabelo:"careca",corC:"#f1ede4",barba:"cheia",chapeu:"palha",roupa:"camisa",cor:"#fffaf0",botao:"#e8dcc4",calca:"#f6eedd",manga:"media",pe:"sandalia",sapato:"#8a5a34",guias:[["#ffffff","#141010","#ffffff"]]},mae:{mand:102,boch:1.2,nar:1.1,esc:.97,pele:"#84502f",mulher:1,velho:1,cabelo:"pano",corP:"#fffaf0",corC:"#dcd6cc",brinco:1,roupa:"vestido",cor:"#fffaf0",cor2:"#f1e2bd",gola2:"#ffffff",decote:556,manga:"media",saia:1,corS:"#fffaf0",barra:"#ffffff",renda:1,roda:172,saiaL:262,pe:"sandalia",sapato:"#efe2c8",barriga:.5,guias:[["#ffffff","#5fb0dc","#ffffff"],["#d23a2a","#ffffff","#f0c23a","#ffffff"]]},garcom:{nar:.8,mand:89,pele:"#d9a074",cabelo:"curto",corC:"#4a2c18",iris:"#5a4a2a",roupa:"colete",cor:"#2b2326",camisaC:"#fbf6ea",mangaC:"#fbf6ea",gravata:"borboleta",calca:"#2b2326",avental:"#fbf6ea",pe:"sapato",sapato:"#17110f"},doutor:{nar:1.12,mand:100,pele:"#6b4028",cabelo:"curto",corC:"#17100d",barba:"cheia",oculos:1,iris:"#3a1c10",roupa:"jaleco",cor:"#fbfbf6",camisaC:"#8fc0d8",gravata:"#2f5f9c",calca:"#46566b",pe:"sapato",sapato:"#2a1d18"},amiga:{nar:.76,mand:88,olhoR:35,pele:"#e0ac80",mulher:1,cabelo:"longo",corC:"#5a3318",iris:"#6a4a22",roupa:"camiseta",cor:"#e0607a",calca:"#4a5f8a",dentro:1,cinto:"#8a4a2a",pe:"tenis",sapato:"#f3b23a"},amigo:{mand:90,nar:1.1,quei:.9,pele:"#6a3f27",cabelo:"black",corC:"#17100d",iris:"#3a1c10",roupa:"camiseta",cor:"#7a5fb0",calca:"#39404f",pe:"tenis",sapato:"#c2281f"},viz:{mand:103,boch:1.2,nar:1.1,pele:"#95592f",mulher:1,cabelo:"trancas",corC:"#1a110e",brinco:1,iris:"#4a2614",roupa:"camiseta",decote:548,cor:"#e7a62c",dentro:1,saia:1,corS:"#8a3f6b",roda:140,saiaL:240,pe:"sandalia",sapato:"#5a3318",barriga:.5,larg:1.06},dirigente:{mand:103,boch:1.15,nar:1.15,pele:"#84502f",velho:1,cabelo:"careca",corC:"#d8d0c4",barba:"cavanhaque",iris:"#3a1c10",roupa:"bata",cor:"#fffaf0",decote:556,hem:216,manga:"media",calca:"#f6eedd",renda:1,pe:"sandalia",sapato:"#c9ad80",barriga:.6,guias:[["#ffffff","#5fb0dc","#ffffff"],["#d23a2a","#ffffff"]]},filho:{mand:90,nar:1,esc:.92,pele:"#95592f",cabelo:"curto",corC:"#1a110e",iris:"#4a2614",roupa:"camiseta",cor:"#e08a2f",calca:"#3f5a8a",pe:"tenis",sapato:"#fbf5e8"},pessoa1:{nar:.8,mand:92,pele:"#c98f63",cabelo:"curto",corC:"#3a2415",iris:"#5a3c1e",roupa:"camisa",cor:"#fbf7ee",calca:"#e8e0cf",pe:"sapato",sapato:"#8a6a4a"},pessoa2:{mand:94,nar:1.05,pele:"#7a4a2c",mulher:1,cabelo:"trancas",corC:"#17100d",brinco:1,roupa:"vestido",cor:"#fff8ea",cor2:"#7fb3c8",manga:"curta",saia:1,corS:"#fff8ea",barra:"#7fb3c8",roda:140,pe:"sandalia",sapato:"#c79a5b"},pessoa3:{nar:.74,mand:86,olhoR:35,pele:"#e4b48a",mulher:1,cabelo:"longo",corC:"#7a4a22",brinco:1,iris:"#5f6a3a",roupa:"vestido",cor:"#fdf6e6",cor2:"#e8a0a0",manga:"curta",saia:1,corS:"#fdf6e6",barra:"#e8a0a0",roda:146,pe:"sandalia",sapato:"#c79a5b"}};Dt.pessoa4={pele:"#95592f",mand:98,nar:1.08,cabelo:"careca",corC:"#1a110e",barba:"cheia",iris:"#3a1c10",roupa:"camiseta",cor:"#f6f0e2",calca:"#d9cfba",pe:"sandalia",sapato:"#6b4a2f"};Dt.pessoa5={pele:"#6a3f27",mand:90,cabelo:"black",corC:"#17100d",iris:"#3a1c10",roupa:"camisa",cor:"#f8f3e6",manga:"media",calca:"#efe8d8",pe:"tenis",sapato:"#7a5535"};Dt.vovo2={...Dt.vovo,cor:"#fbf5ea",cor2:"#e4d4b4",corS:"#f6f0e2",barra:"#e4d4b4"};Dt.euB={...Dt.eu,cor:"#fdfbf4",cor2:"#fdfbf4",botao:"#d9ccb4",calca:"#3a4a63"};Dt.zeC={...Dt.ze,chapeu:null};Dt.senhor={mand:94,nar:1.12,boch:.95,esc:.96,pele:"#c48c60",velho:1,cabelo:"careca",corC:"#a39c90",corSob:"#8f887c",barba:"cheia",iris:"#5a4632",roupa:"camisa",cor:"#7f8a78",botao:"#4a4a40",calca:"#5a5348",manga:"longa",pe:"sapato",sapato:"#4a3a2c"};Dt.amigoB={...Dt.amigo,roupa:"camisa",cor:"#fffaf0",cor2:"#fffaf0",botao:"#d9ccb4",manga:"media",calca:"#f1e8d4",pe:"sandalia",sapato:"#8a5a34",guias:[["#6b3a1c","#6b3a1c","#ffffff"]]};Dt.vizN={...Dt.viz,cor:"#fff8ea",corS:"#b8322c",barra:"#fff1d6",guias:[["#ffffff","#ffffff","#7fc4e0"]]};Dt.ogan={...Dt.pessoa5,roupa:"bata",cor:"#fffaf0",decote:556,hem:232,manga:"media",guias:[["#ffffff","#5fb0dc"]]};Dt.filhoO={...Dt.filho,cor:"#f08a2a",guias:[["#2f8f4a","#2f8f4a","#ffffff"]]};Dt.cac1={...Dt.amigo,roupa:"bata",cor:"#8c4a8e",cor2:"#8c4a8e",decote:556,hem:226,manga:"media",calca:"#4a2f2a",pe:"sandalia",sapato:"#6b3a1c"};Dt.cac2={mand:100,nar:1.12,pele:"#6b4028",cabelo:"curto",corC:"#17100d",barba:"cheia",iris:"#3a1c10",roupa:"bata",cor:"#d1622a",decote:556,hem:226,manga:"media",calca:"#4a2f2a",pe:"sandalia",sapato:"#6b3a1c"};Dt.cac3={mand:92,nar:1.1,pele:"#5f3822",cabelo:"careca",corC:"#17100d",barba:"cavanhaque",iris:"#3a1c10",roupa:"bata",cor:"#2f7f8c",decote:556,hem:226,manga:"media",calca:"#4a2f2a",pe:"sandalia",sapato:"#6b3a1c"};Dt.moca={...Dt.amiga,nar:.98,mand:91,pele:"#a4643d",corC:"#1c110c",iris:"#4a2614",cor:"#fff4e0",calca:"#33304a",cinto:"#1c1214",sapato:"#c01d1a",brinco:1,guias:[["#c01d1a","#1c1214"]]};Dt.zeM={mand:93,nar:1.02,quei:1.1,pele:"#8a5533",cabelo:"curto",corC:"#120c0a",barba:"bigode",barbaFeita:1,chapeu:"palha",fita:"#c01d1a",iris:"#3a1c10",roupa:"camisa",cor:"#fbf3df",cor2:"#fbf3df",botao:"#c9a878",manga:"media",mangaL:1.05,calca:"#c79a62",pe:"sandalia",sapato:"#7a4a28",faixa:"#c01d1a",olhoAberto:.88};Dt.tata={mand:99,nar:1.14,boch:1.05,pele:"#5f3822",cabelo:"curto",corC:"#8d877e",iris:"#3a1c10",roupa:"camisa",cor:"#fffaf0",cor2:"#fffaf0",botao:"#d9ccb4",manga:"longa",calca:"#f6eedd",pe:"sapato",sapato:"#f1e6d0",guias:[["#ffffff","#5fb0dc","#ffffff"],["#ffffff"]]};Dt.pas1={mand:94,nar:.92,pele:"#d2a077",cabelo:"curto",corC:"#3a2415",iris:"#5a3c1e",roupa:"terno",cor:"#3f6f9a",colete:"#325a80",camisaC:"#fdf3df",botao:"#f1d9a0",gravata:"#d8402a",calca:"#3a668f",pe:"sapato",sapato:"#5a3a22"};Dt.pas1B={...Dt.pas1,cor:"#fffaf0",colete:"#fbf3e0",calca:"#f6eedd",gravata:"#e9dcc2",sapato:"#efe2c8"};Dt.pas2={mand:92,nar:.95,pele:"#a4643d",mulher:1,cabelo:"coque",corC:"#1c110c",brinco:1,batom:"#b3262a",iris:"#4a2614",roupa:"vestido",cor:"#d8402f",cor2:"#ffcf5a",gola2:"#ffcf5a",manga:"curta",saia:1,corS:"#d8402f",barra:"#ffcf5a",roda:166,saiaL:236,pe:"sandalia",sapato:"#7a2a20"};Dt.pas2B={...Dt.pas2,cor:"#fffaf0",cor2:"#f3e4c4",gola2:"#ffffff",corS:"#fffaf0",barra:"#f3e4c4",sapato:"#efe2c8"};Dt.pas3={mand:91,nar:1.08,pele:"#7a4a2c",cabelo:"curto",corC:"#17100d",iris:"#3a1c10",roupa:"camisa",cor:"#f0a92e",cor2:"#f0a92e",botao:"#7a3a1c",manga:"media",mangaL:1.05,calca:"#2f7f74",pe:"sapato",sapato:"#5a3a22"};Dt.pas3B={...Dt.pas3,cor:"#fffaf0",cor2:"#fffaf0",botao:"#e2d3b4",calca:"#f6eedd",sapato:"#efe2c8"};Dt.hoje={...Dt.amiga,nar:1,mand:92,pele:"#8a5533",cabelo:"black",corC:"#1d120e",iris:"#4a2614",brinco:1,cor:"#e0457a",calca:"#35507e",cinto:"#f3b23a",sapato:"#fbf5e8"};Dt.hojeB={...Dt.hoje,cor:"#fffdf6",calca:"#fbf3e2",cinto:"#e9dcc2"};Dt.ere={esc:.7,cabE:1.3,mand:96,boch:1.32,nar:.86,olhoR:37,pele:"#95592f",cabelo:"curto",corC:"#1a110e",iris:"#4a2614",roupa:"camiseta",cor:"#6fc7ee",calca:"#ff86b4",bermuda:1,pe:"descalco",guias:[["#ff9ec4","#ffffff","#7fd0f0","#ffffff"]]};Dt.mirim={esc:.7,cabE:1.3,mand:95,boch:1.26,nar:.9,olhoR:36,pele:"#784730",cabelo:"curto",corC:"#120c0a",iris:"#3a1c10",chapeu:"cartola",fita:"#c01d1a",roupa:"camiseta",cor:"#241d20",calca:"#b01a1f",bermuda:1,pe:"descalco",capa:"#1c1518",forro:"#c01d1a",golaCapa:"#1c1518",capaL:420,guias:[["#c01d1a","#141010"]]};Dt.sIem={...Dt.pessoa2,cor:"#fffaf0",cor2:"#6fc0e0",corS:"#fffaf0",barra:"#6fc0e0",guias:[["#bfe6f5","#ffffff","#6fc0e0","#ffffff"]]};Dt.sIan={...Dt.ela,cor2:"#e0662a",barra:"#f3c25a",guias:[["#e0662a","#ffb84a"]]};Dt.sOgu={...Dt.amigo,roupa:"camisa",cor:"#fffaf0",cor2:"#fffaf0",botao:"#d9ccb4",manga:"media",calca:"#f1e8d4",pe:"sandalia",sapato:"#8a5a34",cabelo:"curto",barba:"cavanhaque",guias:[["#c8231d","#c8231d","#ffffff"]]};Dt.sOxu={...Dt.mae,velho:0,mand:94,boch:1.1,nar:1,barriga:.2,esc:1,cabelo:"pano",corP:"#f3c33c",cor2:"#f3c33c",barra:"#f3c33c",guias:[["#f0b42a","#ffe08a"]]};Dt.sOxa={...Dt.dirigente,guias:[["#ffffff"],["#ffffff","#f4ecd8"]]};Dt.mora={...Dt.viz,mand:97,cabelo:"coque",cor:"#f6efe0",decote:548,corS:"#d8593a",barra:"#ffd06a",guias:[["#c8231d","#ffffff"]]};Dt.menina={esc:.66,cabE:1.32,mand:94,boch:1.3,nar:.84,olhoR:37,pele:"#8a5533",mulher:1,cabelo:"black",corC:"#1d120e",iris:"#4a2614",roupa:"vestido",cor:"#ffcf4a",cor2:"#ffffff",gola2:"#ffffff",manga:"curta",saia:1,corS:"#ffcf4a",barra:"#ffffff",roda:150,saiaL:210,pe:"sandalia",sapato:"#e0662a"};Dt.mirimS={...Dt.mirim,chapeu:null};Dt.mac={mand:97,nar:1.08,pele:"#7a4a2c",cabelo:"trancas",corC:"#17100d",barba:"cavanhaque",iris:"#3a1c10",roupa:"camisa",cor:"#fffaf0",cor2:"#fffaf0",botao:"#d9ccb4",manga:"media",mangaL:1.05,calca:"#2f4a86",pe:"tenis",sapato:"#ff5a3c",guias:[["#c8231d","#ffffff","#2f6fb4","#ffffff","#f0b42a"]]};Dt.toc={mand:98,nar:1.14,boch:1.05,pele:"#5f3822",velho:1,cabelo:"curto",corC:"#b9b1a4",barba:"bigode",corSob:"#b9b1a4",chapeu:"palha",fita:"#2a1a14",iris:"#3a1c10",roupa:"colete",cor:"#7a2f22",camisaC:"#fff3da",mangaC:"#fff3da",gravata:"borboleta",calca:"#3a2f2c",pe:"sapato",sapato:"#1f1512"};Dt.ond2={mand:92,nar:.98,boch:1.06,pele:"#9a5f38",mulher:1,cabelo:"black",corC:"#1a110e",brinco:1,iris:"#4a2614",roupa:"vestido",cor:"#fffdf6",cor2:"#2fb3c4",gola2:"#ffffff",manga:"curta",saia:1,corS:"#fffdf6",barra:"#2fb3c4",roda:150,saiaL:222,pe:"descalco",rosa:"#fff6e4",guias:[["#bfe6f5","#ffffff","#6fc0e0","#ffffff"]]};Dt.ond1={mand:95,nar:1.08,pele:"#6a3f27",cabelo:"curto",corC:"#17100d",iris:"#3a1c10",roupa:"camisa",cor:"#fffdf6",cor2:"#fffdf6",botao:"#d9ccb4",manga:"media",calca:"#fbf3e2",bermuda:1,pe:"descalco",guias:[["#ffffff","#5fb0dc","#ffffff"]]};Dt.pgira={mand:93,nar:1,boch:1.02,pele:"#8a5533",mulher:1,cabelo:"longo",corC:"#17100d",brinco:1,batom:"#a80f1d",iris:"#3a1c10",roupa:"vestido",cor:"#b8111f",cor2:"#17100f",gola2:"#17100f",manga:"media",saia:1,corS:"#b8111f",barra:"#17100f",renda:1,roda:178,saiaL:262,pe:"sandalia",sapato:"#17100f",rosa:"#ff2f45",olhoAberto:.92,guias:[["#c01d1a","#141010"]]};Dt.nina={mand:92,nar:.95,boch:1.1,pele:"#b57549",mulher:1,cabelo:"coque",corC:"#3a1f14",brinco:1,iris:"#5a3418",roupa:"camiseta",decote:548,cor:"#f5b52e",dentro:1,manga:"media",saia:1,corS:"#33406e",barra:"#f5b52e",roda:140,saiaL:244,pe:"sandalia",sapato:"#7a3a1c"};Dt.quim={mand:91,nar:.96,pele:"#8a5533",mulher:1,cabelo:"black",corC:"#17100d",oculos:1,brinco:1,iris:"#4a2614",roupa:"jaleco",cor:"#fbfdff",camisaC:"#ffd24a",calca:"#34507a",pe:"tenis",sapato:"#ff6a4a"};Dt.leo={mand:96,nar:1.06,boch:1.04,pele:"#a4643d",cabelo:"curto",corC:"#1c110c",barbaFeita:.8,iris:"#4a2614",roupa:"camiseta",cor:"#e4572e",calca:"#39486b",pe:"tenis",sapato:"#fbf5e8"};Dt.foto={mand:101,nar:.9,quei:1.08,pele:"#d2a077",cabelo:"curto",corC:"#6b4a2a",iris:"#5a4a2a",roupa:"terno",cor:"#6b4f8a",colete:"#5a4076",camisaC:"#f3e6c8",botao:"#e2c48a",gravata:"#3f9a7a",calca:"#544070",pe:"sapato",sapato:"#2a1a22"};Dt.oya={mand:92,nar:1.02,boch:1.02,pele:"#8a4f2e",mulher:1,cabelo:"black",corC:"#1a100d",brinco:1,iris:"#4a2614",roupa:"vestido",cor:"#d8402a",cor2:"#f3b03a",gola2:"#f3b03a",manga:"bufa",saia:1,corS:"#d8402a",barra:"#f3b03a",roda:214,saiaL:322,pe:"descalco",ade:"#f0bc4a",guias:[["#c8462a","#ffb84a"],["#7a2a1a","#e0662a"]]};Dt.mino={...Dt.ere,pele:"#7a4a2c",cor:"#fff3da",calca:"#c9702f",guias:[["#e0662a","#ffb84a"]]};Dt.zeP={...Dt.ze,fino:3.2};Dt.lia={mand:92,nar:.92,boch:1.08,fino:3.2,pele:"#b9784c",mulher:1,cabelo:"cachos",corC:"#3a1d12",tiara:"#ffd23f",iris:"#5a3418",batom:"#c8434a",roupa:"camiseta",decote:548,cor:"#ff6b3d",dentro:1,cinto:"#8a3a1c",calca:"#3b5b92",pe:"tenis",sapato:"#fff4e0"};var Vn=(i,t,e,n,s,r,a)=>{let o=Math.abs(i)-n+a,c=Math.abs(t)-s+a,l=Math.abs(e)-r+a;return Math.hypot(Math.max(o,0),Math.max(c,0),Math.max(l,0))+Math.min(Math.max(o,c,l),0)-a},Ri=[0,34,19],al={chave(i){let t=new re,e="#e6b03c",n=(r,a,o)=>{let c=Ie(r,a,o,-36,0,0,120,0,0,9.5,8.5);return c=$t(c,Math.hypot(Math.hypot(r+62,a)-30,o)-10.5,8),c=$t(c,Math.hypot(Math.hypot(r+34,a)-13,o)-4,6),c=$t(c,Vn(r-104,a-22,o,7,20,5.5,2.5),5),c=$t(c,Vn(r-84,a-17,o,6,14,5.5,2.5),5),c=$t(c,Vn(r-119,a-15,o,5,13,5.5,2.5),4),c+.5*Pe(r/9,a/9,o/9)},s=new ne(ge(n,[-112,-48,-18,136,52,18],3.6,{pinta:()=>ft(e),ao:8}),i.metal);return t.add(s),t.position.set(...Ri),t.userData.ponta=[128,0,0],t},vela(i,{h:t=150,cera:e="#fdf6e6"}={}){let n=new re,s=new ne(ge((a,o,c)=>{let l=Math.hypot(o,c),h=Math.max(l-17,Math.abs(a-t*.32)-t*.5)-2;return h=$t(h,de(a,o,c,t*.8,0,0,8,18,18),5),[[.6,1,5],[2.4,.7,7],[4.4,.9,6]].forEach(([d,u,m])=>{h=$t(h,Ie(a,o,c,t*.8,Math.cos(d)*17,Math.sin(d)*17,t*(.8-.42*u),Math.cos(d)*18.5,Math.sin(d)*18.5,m*.8,m),6)}),h+.6*Pe(a/12,o/12,c/12)},[-t*.24,-30,-30,t*.9,30,30],3.8,{pinta:()=>ft(e),ao:8}),i.cera);n.add(s);let r=new ne(ge((a,o,c)=>Ie(a,o,c,t*.8,0,0,t*.8+17,2,0,2.6,2),[t*.76,-8,-8,t*.8+24,10,8],1.6,{pinta:()=>ft("#1a1210")}),i.fosco);return n.add(r),n.position.set(...Ri),n.userData.ponta=[t*.8+22,2,0],n},comanda(i){let t=new re,e=(n,s,r,a,o=i.pano)=>{let c=new ne(ge(n,s,r,{pinta:()=>ft(a),ao:8}),o);return t.add(c),c};return e((n,s,r)=>Vn(n,s,r,66,88,7,3),[-72,-94,-12,72,94,12],4,"#7a4222"),e((n,s,r)=>Vn(n,s+2,r-9,58,78,4,1.5)+.4*Pe(n/14,s/14,2),[-64,-86,2,64,82,16],3.4,"#fdf6e4"),e((n,s,r)=>Vn(n,s-80,r-13,24,10,6,3),[-30,66,2,30,96,24],3,"#c9a23c",i.metal),[[1,46,30,.8],[1,20,40,1],[1,-6,34,.9],[1,-32,38,1]].forEach(([,n,s,r],a)=>e((o,c,l)=>Math.max(Ie(o,c,l,-s,n+2*Math.sin(a),13.4,s*r,n-2*Math.sin(a*2),13.4,2.2,2.2),-(l-11)),[-50,n-8,9,50,n+8,18],2.2,"#8a6a5a",i.fosco)),t.position.set(22,58,24),t.rotation.set(-.12,0,-.12),t},lapis(i){let t=new re,e=(n,s,r)=>{t.add(new ne(ge(n,s,2.6,{pinta:()=>ft(r),ao:6}),i.pano))};return e((n,s,r)=>Ie(n,s,r,-54,0,0,34,0,0,5.2,5.2),[-62,-9,-9,42,9,9],"#d8402a"),e((n,s,r)=>Ie(n,s,r,-56,0,0,-72,0,0,5,1.4),[-78,-8,-8,-50,8,8],"#f0d2a0"),e((n,s,r)=>Ie(n,s,r,-70,0,0,-77,0,0,2.4,1),[-82,-5,-5,-66,5,5],"#1a1210"),t.position.set(14,62,24),t.rotation.set(0,-.5,.75),t.userData.ponta=[-78,0,0],t},celular(i){let t=new re;return t.add(new ne(ge((e,n,s)=>Vn(e,n,s,36,68,6,5),[-42,-74,-10,42,74,10],3.4,{pinta:()=>ft("#1a1a22"),ao:6}),i.olho)),t.add(new ne(ge((e,n,s)=>Vn(e,n,s+6,31,60,2.4,1.5),[-36,-66,-12,36,66,0],3,{pinta:()=>ft("#a8d8ff")}),i.luzcel)),t.position.set(8,62,24),t},mala(i){let t=new re,e=(n,s,r,a,o=i.pano)=>t.add(new ne(ge(n,s,r,{pinta:typeof a=="function"?a:()=>ft(a),ao:16}),o));return e((n,s,r)=>Vn(n,s,r,150,108,46,24)+1.4*Pe(n/30,s/30,r/30),[-162,-120,-58,162,120,58],6.5,"#8a4a2a"),[-1,1].forEach(n=>e((s,r,a)=>Vn(s-n*88,r,a,13,112,50,8),[n*88-20,-122,-60,n*88+20,122,60],5,"#d8a45c")),e((n,s,r)=>{let a=Math.hypot(Math.max(Math.abs(n)-34,0),s-112);return Math.hypot(Math.abs(a)-24,r)-7.5+(s<106?20:0)},[-74,100,-14,74,150,14],4,"#5a2f1c"),e((n,s,r)=>Vn(n,s-60,r-48,20,14,8,4),[-26,40,36,26,80,62],3.6,"#e2b04a",i.metal),t},pao(i,{meio:t=0}={}){let e=new re,n=new ne(ge((s,r,a)=>{let o=t?s-26:s,c=de(o,r,a,0,0,0,52,30,30);return[-24,0,24].forEach(l=>{c=En(c,Ie(o,r,a,l-8,-14,30,l+8,14,30,5,5),5)}),c+=.8*Pe(o/14,r/14,a/14),t?me(c,o-1.5*Pe(r/7,a/7,3),2):c},[-60,-38,-38,60,38,40],3.6,{pinta:(s,r,a)=>t&&s>22?oe(ft("#f7e3b8"),ft("#e8c98e"),.5+.5*Pe(r/6,a/6,1)):oe(ft("#c98a3e"),ft("#f0cf90"),Lt(24,32,a)*.6)}),i.pano);return t&&(n.rotation.z=he),e.add(n),e.position.set(t?0:6,t?40:46,34),e},bandeja(i){let t=new re,e=(n,s,r,a,o)=>{let c=new ne(ge(n,s,r,{pinta:()=>ft(a),ao:8}),o);return t.add(c),c};return e((n,s,r)=>$t(Math.hypot(Math.max(Math.hypot(n,s)-96,0),r)-3.6,Math.hypot(Math.hypot(n,s)-98,r-5)-4.6,5),[-108,-108,-10,108,108,16],4,"#cfd6dc",i.metal),e((n,s,r)=>{let a=Math.hypot(n+30,s),o=26+(r-10)*.16,c=Math.max(a-o,Math.abs(r-30)-22)-2;return c=Math.max(c,-(Math.hypot(a-0,Math.max(0,20-r))-o+6)),$t(c,Math.hypot(Math.hypot(n+66,r-30)-13,s)-4,3)},[-92,-36,4,8,36,58],3,"#fffaf0",i.olho),e((n,s,r)=>Math.max(Math.hypot(n+30,s)-24,Math.abs(r-42)-2),[-60,-30,36,0,30,48],3,"#4a2412",i.olho),e((n,s,r)=>{let a=Math.hypot(n-42,s+8);return Math.max(Math.abs(a-19-(r-10)*.1)-2.6,Math.abs(r-36)-28)},[10,-40,4,74,24,68],2.8,"#d8f0f4",i.olho),t.position.set(0,26,22),t},fosforo(i){let t=new re;return t.add(new ne(ge((e,n,s)=>Ie(e,n,s,-10,0,0,84,0,0,3.2,3),[-16,-6,-6,90,6,6],2,{pinta:()=>ft("#e8c890")}),i.pano)),t.add(new ne(ge((e,n,s)=>de(e,n,s,86,0,0,8,5.4,5.4),[74,-8,-8,98,8,8],2,{pinta:()=>ft("#7a1c14")}),i.pano)),t.position.set(8,62,22),t.userData.ponta=[92,0,0],t},bengala(i,{h:t=330}={}){let e=new re;return e.add(new ne(ge((n,s,r)=>{let a=Ie(n,s,r,8,0,0,-t,0,0,9,7)+.9*Pe(n/16,s/9,r/9);return $t(a,Math.max(Math.hypot(Math.hypot(n-6,s-26)-26,r)-9.5,-n-2),6)},[-t-12,-18,-16,48,66,16],4.6,{pinta:()=>ft("#7a4a26")}),i.pano)),e.position.set(...Ri),e},pirulito(i){let t=new re,e=(n,s,r,a,o)=>t.add(new ne(ge(n,s,r,{pinta:typeof a=="function"?a:()=>ft(a),ao:6}),o));return e((n,s,r)=>Ie(n,s,r,-30,0,0,120,0,0,5.4,5.4),[-40,-9,-9,130,9,9],2.6,"#fff6e6",i.pano),e((n,s,r)=>de(n,s,r,172,0,0,62,62,19)+.5*Math.sin(Math.hypot(n-172,s)*.42-Math.atan2(s,n-172)),[104,-68,-24,240,68,24],3.2,(n,s)=>((Math.hypot(n-172,s)/21-Math.atan2(s,n-172)/ae)%1+1)%1<.5?ft("#ff5f9e"):ft("#fff3da"),i.olho),t.position.set(...Ri),t.userData.ponta=[172,0,0],t},flor(i){let t=new re,e=(n,s,r,a,o=i.pano)=>t.add(new ne(ge(n,s,r,{pinta:()=>ft(a),ao:6}),o));return e((n,s,r)=>Ie(n,s,r,-46,0,0,150,6,0,5,4),[-56,-10,-10,160,16,10],2.6,"#3f7a3c"),[[150,8,0,1],[112,-24,10,.82],[84,26,8,.74],[176,-14,6,.7]].forEach(([n,s,r,a])=>{e((o,c,l)=>{let h=Math.hypot(o-n,c-s),d=Math.atan2(c-s,o-n),u=(21+7*Math.cos(d*5))*a;return Math.max(h-u,Math.abs(l-r)-7*a)-3},[n-36,s-36,r-14,n+36,s+36,r+14],2.8,"#fffdf4"),e((o,c,l)=>jn(o,c,l,n,s,r+9*a,8*a),[n-12,s-12,r-4,n+12,s+12,r+22],2.4,"#f3c23a")}),t.position.set(...Ri),t.userData.ponta=[150,8,0],t},copo(i){let t=new re;return t.add(new ne(ge((e,n,s)=>{let r=Math.hypot(n,s),a=22+e*.07;return Math.max(Math.abs(r-a)-2.6,Math.abs(e-6)-38,-0)-1+0},[-40,-34,-34,52,34,34],3.2,{pinta:()=>ft("#d8f0f4")}),i.olho)),t.position.set(0,36,24),t},xicara(i){let t=new re,e=(r,a,o,c,l)=>t.add(new ne(ge(r,a,o,{pinta:typeof c=="function"?c:()=>ft(c),ao:6}),l)),n=ft("#fffaf0"),s=ft("#c01d1a");return e((r,a,o)=>{let c=Math.hypot(a,o),l=31+9*Lt(-34,30,r),h=Math.max(Math.abs(c-l)-2.4,Math.abs(r)-32)-1.6;return h=$t(h,Math.max(c-l+3,Math.abs(r+30)-4)-2,4),$t(h,Math.hypot(Math.hypot(r-2,a-48)-17,o)-5,4)},[-42,-52,-52,42,78,52],2.8,r=>r>14&&r<21?s:n,i.olho),e((r,a,o)=>Math.max(Math.hypot(a,o)-36,Math.abs(r-20)-3),[14,-42,-42,28,42,42],3,"#3a1a0c",i.olho),t.position.set(0,40,34),t.rotation.x=-1.2,t},recoreco(i){let t=new re,e=n=>Math.max(0,Math.sin(n*.34))*Lt(-62,-46,n)*Lt(196,180,n);return t.add(new ne(ge((n,s,r)=>Math.max(Math.hypot(s,r)-27,Math.abs(n-66)-150)-3+6.5*e(n)*Lt(-6,16,r)+.6*Pe(n/16,s/9,r/9),[-92,-36,-36,226,36,36],3.2,{pinta:(n,s,r)=>oe(ft("#c98a42"),ft("#5a2f14"),.85*e(n)*Lt(0,16,r)),ao:12}),i.pano)),[-74,206].forEach(n=>t.add(new ne(ge((s,r,a)=>Math.max(Math.hypot(r,a)-31,Math.abs(s-n)-8)-2,[n-13,-36,-36,n+13,36,36],3,{pinta:()=>ft("#c8231d"),ao:8}),i.pano))),t.position.set(0,34,30),t.userData.ponta=[70,0,28],t},vareta(i){let t=new re;return t.add(new ne(ge((e,n,s)=>Ie(e,n,s,-64,0,0,168,0,0,6.4,5)+.4*Pe(e/9,n/6,s/6),[-74,-11,-11,178,11,11],2.6,{pinta:()=>ft("#f0d2a0")}),i.pano)),t.position.set(...Ri),t.userData.ponta=[166,0,0],t},chifre(i,{lado:t=1,cor1:e="#3a2418",cor2:n="#ffeec6"}={}){let r=new Uint8Array(16384),a=ft(e),o=ft(n);for(let u=0;u<64;u++)for(let m=0;m<64;m++){let g=u/64,x=m/64*ae,p=.3+.7*qt(.62+.55*Math.cos(x-1.1)),f=1-.16*(.5+.5*Math.sin(g*92))*qt(1-g*1.8),M=oe(a,o,Lt(.02,.5,g));for(let A=0;A<3;A++)r[(u*64+m)*4+A]=Math.round(255*qt(M[A]*p*f));r[(u*64+m)*4+3]=255}let c=new yi(r,64,64);c.wrapS=xi,c.wrapT=bn,c.repeat.set(1/1.2,1/1.601),c.magFilter=c.minFilter=Ve,c.needsUpdate=!0;let l=new re,h=new oi({vertexColors:!0,roughness:.42,emissive:"#ffffff",emissiveMap:c,emissiveIntensity:.95}),d=new Ue(h,{nu:48,nv:20,raio:u=>(27*Math.pow(1-u,.78)+2.2)*(1+.055*Math.sin(u*92)*qt(1-u*1.8)),pinta:u=>xt.e(oe(a,o,Lt(.02,.5,u)),.5)});return d.segue(qe([[-40,0,t*8],[8,0,t*-6],[66,0,t*-20],[124,0,t*-6],[172,0,t*46],[190,0,t*112]],30),[0,1,0]),l.add(d.malha),l.position.set(...Ri),l.userData.ponta=[190,0,t*112],l},lupa(i){let t=new re;return t.add(new ne(ge((e,n,s)=>Ie(e,n,s,-58,0,0,54,0,0,10,8),[-72,-14,-14,66,14,14],3,{pinta:()=>ft("#2a2f3a")}),i.pano)),t.add(new ne(ge((e,n,s)=>Math.hypot(Math.hypot(e-122,n)-60,s)-7.5,[50,-72,-12,194,72,12],3.2,{pinta:()=>ft("#ffcf5a"),ao:6}),i.metal)),t.position.set(...Ri),t.userData.ponta=[122,0,0],t},panama(i){return rl(i,"panama","#fbf5e6","#c01d1a")},cartola(i){return rl(i,"cartola","#1c1717","#c01d1a")},palha(i){return rl(i,"palha","#dcb45c","#8a5a2c")}};function rl(i,t,e,n){let s=new re,r=sl[t],[a,o]=r.tira,c=new re;return c.add(new ne(ge(r.f,r.b,6.5,{pinta:(l,h,d)=>h>a&&h<o&&Math.hypot(l,d)<r.a+12?ft(n):ft(e),ao:14}),i.pano)),c.position.set(-188,-78,0),s.add(c),s.userData.eixo=c,s.position.set(0,56,12),s}var Cn={raiz:[0,3],giro:[3,1],q:[4,3],qr:[7,3],tr:[10,3],o:[13,2],of:[15,2],cab:[17,3],e:[20,23],d:[43,23],pe:[66,7],pd:[73,7],olhar:[80,2],olho:[82,2],pal:[84,1],sob:[85,3],boca:[88,5]},Fe=93,Cs=new Array(Fe),an=(i,t,e,n,s)=>{let[r,a]=Cn[i];for(let o=0;o<a;o++)Cs[r+o]=[t,e,n,s]};an("raiz",0,1,0,0);an("giro",2.3,.86,0,.02);an("q",2.3,.72,0,0);an("qr",2.4,.74,0,0);an("tr",2.5,.66,0,.05);an("o",3,.7,0,.04);an("of",3,.7,0,.04);an("cab",3.1,.68,0,.02);an("pe",9,1,0,0);an("pd",9,1,0,0);an("olhar",15,1,0,-.09);an("olho",11,.85,0,-.04);an("pal",6,1,0,0);an("sob",7,.75,0,-.04);an("boca",9,.82,0,0);["e","d"].forEach(i=>{let[t]=Cn[i],e=(n,s,r,a,o)=>{for(let c=n;c<n+s;c++)Cs[t+c]=[r,a,0,o]};e(0,3,3.3,.72,.05),e(3,6,3.7,.66,.09),e(9,1,2.6,.9,.04),e(10,8,5,.78,.12),e(18,5,0,1,.03)});var vr={neutro:{olho:1,pal:0,sob:[0,0,0],boca:[1.08,.34,0,0,0]},calmo:{olho:.8,pal:.25,sob:[.1,.2,.2],boca:[1.05,.6,0,0,0]},feliz:{olho:.98,pal:.62,sob:[.45,.1,.4],boca:[1.15,1,.3,0,1]},rindo:{olho:.62,pal:.95,sob:[.7,.2,.5],boca:[1.2,1.05,.62,0,1]},sorri:{olho:.95,pal:.45,sob:[.3,.1,.35],boca:[1.14,1,0,0,0]},serio:{olho:.92,pal:.05,sob:[-.3,-.35,0],boca:[.98,.02,0,0,0]},digno:{olho:.96,pal:.14,sob:[.24,.05,.14],boca:[1.06,.55,0,0,0]},firme:{olho:.94,pal:.14,sob:[-.38,-.62,.1],boca:[1,.1,0,0,0]},medo:{olho:1.32,pal:0,sob:[1,1.05,.2],boca:[.95,-.55,.34,.1,.5]},susto:{olho:1.42,pal:0,sob:[1.45,.6,.5],boca:[.72,-.2,.78,.85,0]},triste:{olho:.74,pal:.05,sob:[.15,1.15,-.1],boca:[.92,-.85,0,0,0]},preocupado:{olho:1.02,pal:0,sob:[.4,1,0],boca:[.9,-.4,0,0,0]},cansado:{olho:.55,pal:.1,sob:[0,.8,-.2],boca:[.95,-.35,.1,.3,0]},fechado:{olho:0,pal:.2,sob:[.05,.25,.1],boca:[1.04,.62,0,0,0]},duvida:{olho:1,pal:.05,sob:[.55,.35,.3],boca:[.72,-.1,0,.1,0]},malandro:{olho:.78,pal:.4,sob:[.15,-.2,.55],boca:[1.12,.95,0,0,0]},oh:{olho:1.2,pal:0,sob:[.9,.3,.5],boca:[.75,.1,.5,.8,0]},esforco:{olho:.55,pal:.5,sob:[-.4,-.3,0],boca:[1.05,-.35,.16,0,1]}},Es=(i,t={})=>({p:[i*132,302,26],d:[i*.06,-1,.16],n:[-i,-.05,-.25],c:.28,f:"solta",livre:1,firme:0,peito:.6,...t}),Rs={parado:()=>({q:[0,0,0],qr:[0,0,0],tr:[0,0,0],o:[0,0],of:[0,0],cab:[0,0,0],e:Es(-1),d:Es(1),pe:{p:[-46,0,0],r:[0,-.24,0]},pd:{p:[46,0,0],r:[0,.24,0]}}),espera:()=>({q:[21,-5,0],qr:[0,.09,.085],tr:[.02,-.06,-.145],o:[.15,-.1],cab:[0,0,.075],e:Es(-1,{p:[-122,300,36]}),d:Es(1,{p:[150,312,6]}),pe:{p:[-60,0,18],r:[0,-.46,0]},pd:{p:[42,0,-4],r:[0,.18,0]}}),peito:()=>({q:[-13,-5,0],qr:[0,-.06,-.05],tr:[.09,.05,.09],o:[.45,.45],of:[.7,.7],cab:[.15,0,.13],e:{p:[-22,474,112],d:[.78,.62,0],n:[.05,0,-1],c:.34,f:"reta",livre:0,peito:1},d:{p:[26,458,124],d:[-.78,.62,0],n:[-.05,0,-1],c:.34,f:"reta",livre:0,peito:1}}),peito1:()=>({q:[14,-4,0],qr:[0,.06,.05],tr:[.05,.1,-.08],o:[.3,0],of:[.5,0],cab:[.09,0,.08],e:{p:[14,476,112],d:[.84,.5,.05],n:[.05,0,-1],c:.34,f:"reta",livre:0,peito:1}}),reza:()=>({q:[0,-4,-6],qr:[.03,0,0],tr:[.12,0,0],o:[.4,.4],of:[.8,.8],cab:[.24,0,0],e:{p:[-13,478,150],d:[.1,1,-.1],n:[1,-.05,.02],c:.42,f:"reta",livre:0,peito:1},d:{p:[13,478,150],d:[-.1,1,-.1],n:[-1,-.05,.02],c:.42,f:"reta",livre:0,peito:1}}),abre:({a:i=1}={})=>({q:[0,5,10],qr:[-.06,0,0],tr:[-.15,0,0],o:[.5,.5],of:[-.2,-.2],cab:[-.09,0,0],e:{p:[-150-66*i,414+34*i,104],d:[-.66,.3,.6],n:[.14,.7,.66],c:.32,f:"aberta",livre:0,peito:.6},d:{p:[150+66*i,414+34*i,104],d:[.66,.3,.6],n:[-.14,.7,.66],c:.32,f:"aberta",livre:0,peito:.6}}),ceu:()=>({q:[0,8,6],qr:[-.05,0,0],tr:[-.22,0,0],o:[1.1,1.1],cab:[-.36,0,0],e:{p:[-176,676,60],d:[-.35,.92,.15],n:[.35,.15,.95],c:.62,f:"aberta",livre:0,peito:.4},d:{p:[176,676,60],d:[.35,.92,.15],n:[-.35,.15,.95],c:.62,f:"aberta",livre:0,peito:.4}}),explica:()=>({q:[-20,-4,0],qr:[0,.1,-.075],tr:[.05,.18,.125],o:[-.1,.35],cab:[.05,.08,.1],d:{p:[156,446,150],d:[.42,.3,.84],n:[-.1,.86,.36],c:.24,f:"apoia",livre:0,peito:.7}}),duas:()=>({q:[0,-3,6],tr:[.07,0,0],o:[.3,.3],cab:[.03,0,.07],e:{p:[-132,436,158],d:[-.18,.35,.9],n:[.55,.55,.3],c:.26,f:"apoia",livre:0,peito:.7},d:{p:[132,436,158],d:[.18,.35,.9],n:[-.55,.55,.3],c:.26,f:"apoia",livre:0,peito:.7}}),ombros:()=>({q:[0,-8,0],tr:[-.05,0,0],o:[1.5,1.5],cab:[-.03,0,.2],e:{p:[-204,452,90],d:[-.55,.35,.7],n:[.2,.8,.45],c:.16,f:"aberta",livre:0,peito:.6},d:{p:[204,452,90],d:[.55,.35,.7],n:[-.2,.8,.45],c:.16,f:"aberta",livre:0,peito:.6}}),pensa:()=>({q:[20,-5,0],qr:[0,0,.08],tr:[.08,-.08,-.13],o:[.2,.5],of:[.3,.4],cab:[.05,.03,.15],d:{p:[40,582,150],d:[-.42,.86,-.1],n:[-.15,.2,-1],c:.1,f:[.3,.92,1,1,0,.6,.35,1],livre:0,cab:1},e:{p:[-4,428,132],d:[.96,.12,.1],n:[.05,-.4,-1],c:.3,f:"solta",livre:0,peito:1}}),cintura:()=>({q:[18,-2,0],qr:[0,0,.08],tr:[-.06,0,-.12],o:[.2,.1],cab:[-.04,0,.06],e:{p:[-116,352,34],d:[.42,-.45,.55],n:[.62,.1,-.6],c:.95,f:"apoia",livre:0,peito:.3},d:{p:[116,352,34],d:[-.42,-.45,.55],n:[-.62,.1,-.6],c:.95,f:"apoia",livre:0,peito:.3}}),recua:()=>({q:[0,-16,-34],qr:[-.1,0,0],tr:[-.2,0,0],o:[1.4,1.4],cab:[-.03,0,0],e:{p:[-98,566,146],d:[-.1,.97,.12],n:[.12,0,1],c:.3,f:"aberta",livre:0,peito:.8},d:{p:[98,566,146],d:[.1,.97,.12],n:[-.12,0,1],c:.3,f:"aberta",livre:0,peito:.8}}),mandona:({lado:i=1}={})=>({tr:[.02,.05*i,0],o:i>0?[0,.3]:[.3,0],[i>0?"d":"e"]:{p:[i*140,600,120],d:[i*.05,1,.1],n:[-i*.2,0,1],c:.22,f:"aponta",livre:0,peito:.7}}),aceno:()=>({q:[-18,-3,0],qr:[0,0,-.06],tr:[-.03,0,.12],o:[-.1,1],cab:[0,0,-.1],d:{p:[180,704,64],d:[.12,1,.05],n:[-.1,0,1],c:.55,f:"aberta",livre:0,peito:.5}}),testa:()=>({q:[-16,-9,0],qr:[0,0,-.05],tr:[.1,0,.1],o:[.7,-.1],cab:[.13,0,-.1],e:{p:[-58,790,112],d:[.86,.45,-.05],n:[.1,-.1,-1],c:.72,f:"reta",livre:0,cab:1}}),chapeu:({lado:i=-1}={})=>({q:[-i*20,-4,0],qr:[0,0,-i*.07],tr:[.04,i*.06,i*.13],o:i<0?[.9,-.1]:[-.1,.9],cab:[.09,0,i*.1],[i<0?"e":"d"]:{p:[i*146,806,74],d:[-i*.72,.45,.05],n:[-i*.15,-.75,-.6],c:.75,f:"pinca",livre:0,cab:1}}),festa:()=>({q:[0,8,4],qr:[-.05,0,0],tr:[-.18,0,0],o:[1.4,1.4],cab:[-.22,0,0],e:{p:[-158,772,40],d:[-.18,1,.05],n:[.2,0,1],c:.68,f:"punho",livre:0,peito:.3},d:{p:[158,772,40],d:[.18,1,.05],n:[-.2,0,1],c:.68,f:"punho",livre:0,peito:.3}}),aponta:({lado:i=1,alvo:t=[600,560,200]}={})=>{let e=[i*92,532,0],n=xt.n(xt.s(t,e)),s=xt.m(e,xt.e(n,232));return{tr:[.02,.12*Math.sign(t[0]),0],o:i>0?[0,.3]:[.3,0],[i>0?"d":"e"]:{p:s,d:n,n:[-i*.35*Math.abs(n[2])-0,-.6,-.55*Math.abs(n[0])+.1],c:.34,f:"aponta",livre:0,peito:.2}}},leva:({lado:i=1,p:t=[120,440,150],d:e,n,f:s="solta",c:r=.3,firme:a=0,peito:o=0}={})=>({[i>0?"d":"e"]:{p:t,d:e||[i*.1,.4,.9],n:n||[-i,0,.1],f:s,c:r,livre:0,firme:a,peito:o}}),senta:()=>({q:[0,-116,-14],qr:[-.04,0,0],tr:[.12,0,0],o:[.1,.1],cab:[.02,0,0],e:{p:[-62,214,132],d:[.3,-.3,.9],n:[-.05,-.95,-.3],c:.55,f:"apoia",livre:0,peito:0},d:{p:[62,214,132],d:[-.3,-.3,.9],n:[.05,-.95,-.3],c:.55,f:"apoia",livre:0,peito:0},pe:{p:[-58,0,112],r:[0,-.16,0]},pd:{p:[58,0,112],r:[0,.16,0]}}),solta:({lado:i=0}={})=>({...i<=0?{e:Es(-1)}:{},...i>=0?{d:Es(1)}:{},o:[0,0]})},Mu=i=>{let t={...i},e=n=>n&&{...n,...n.p?{p:typeof n.p=="function"?s=>{let r=n.p(s);return[-r[0],r[1],r[2]]}:[-n.p[0],n.p[1],n.p[2]]}:{},...n.d?{d:[-n.d[0],n.d[1],n.d[2]]}:{},...n.n?{n:[-n.n[0],n.n[1],n.n[2]]}:{}};return t.e=e(i.d),t.d=e(i.e),t.e||delete t.e,t.d||delete t.d,i.q&&(t.q=[-i.q[0],i.q[1],i.q[2]]),["qr","tr","cab"].forEach(n=>{i[n]&&(t[n]=[i[n][0],-i[n][1],-i[n][2]])}),["o","of"].forEach(n=>{i[n]&&(t[n]=[i[n][1],i[n][0]])}),t};function Mr(i){if(typeof i=="string"){let e={};return i.split(" ").forEach(n=>{let s=n[0]==="-";if(s&&(n=n.slice(1)),Rs[n])Object.assign(e,s?Mu(Rs[n]()):Rs[n]());else if(vr[n])Object.assign(e,vr[n]);else throw Error("gesto desconhecido: "+n)}),e}if(Array.isArray(i))return i.reduce((e,n)=>Lo(e,Mr(n)),{});let t={};if(i.g){let e=Rs[i.g](i);i.esp&&(e=Mu(e)),t=e}if(i.olha){let[e,n,s=560]=i.olha,r=Math.atan2(e,s),a=-Math.atan2(n-735,Math.hypot(e,s));t.cab=[qt(a*.62,-.5,.5),qt(r*.66,-1.2,1.2),i.tomba||0],t.olhar=[qt(r*.7,-1,1),qt(-a*1.05,-1,1)]}return i.cara&&Object.assign(t,vr[i.cara]),Lo(t,i)}var Lo=(i,t)=>{let e={...i};for(let n in t)["g","cara","esp","a","lado","alvo","olha","tomba"].includes(n)||(e[n]=(n==="e"||n==="d"||n==="pe"||n==="pd")&&i[n]&&typeof t[n]=="object"?{...i[n],...t[n]}:t[n]);return e},yu=(i,t,e)=>{let[n]=Cn[t];if(t==="e"||t==="d"){let s=(a,o)=>{for(let c=0;c<o.length;c++)i.push([n+a+c,o[c]])},r=(a,o,c)=>{if(typeof c=="function")for(let l=0;l<o;l++)i.push([n+a+l,h=>c(h)[l]]);else s(a,c)};e.p&&r(0,3,e.p),e.d&&r(3,3,e.d),e.n&&r(6,3,e.n),e.c!==void 0&&s(9,[e.c]),e.f&&s(10,typeof e.f=="string"?Zi[e.f]:e.f),(e.livre!==void 0||e.p)&&s(18,[e.livre||0]),(e.firme!==void 0||e.p)&&s(19,[e.firme||0]),(e.peito!==void 0||e.p)&&s(20,[e.peito||0]),(e.mundo!==void 0||e.p)&&s(21,[e.mundo||0]),(e.cab!==void 0||e.p)&&s(22,[e.cab||0]);return}if(t==="pe"||t==="pd"){e.p&&(typeof e.p=="function"?[0,1,2].forEach(s=>i.push([n+s,r=>e.p(r)[s]])):e.p.forEach((s,r)=>i.push([n+r,s]))),e.r&&e.r.forEach((s,r)=>i.push([n+3+r,s]));return}if(t==="olho"&&typeof e=="number"&&(e=[e,e]),typeof e=="function"){let s=Cn[t][1];if(s===1)i.push([n,e]);else for(let r=0;r<s;r++)i.push([n+r,a=>e(a)[r]]);return}(Array.isArray(e)?e:[e]).forEach((s,r)=>i.push([n+r,s]))},Is=i=>(i=qt(i),i*i*i*(i*(i*6-15)+10)),bu=Lo(Lo(Mr("parado"),Mr("neutro")),{raiz:[0,0,0],giro:0,olhar:[0,0],pe:{p:[-46,0,0],r:[0,-.24,0]},pd:{p:[46,0,0],r:[0,.24,0]}}),fg={nega:(i,t,e,n)=>{let s=Math.sin(ae*(n||1.75)*t);i.cab[1]+=e*.3*s,i.cab[2]-=e*.05*s,i.tr[1]-=e*.05*s,i.olhar[0]-=e*.35*s},sim:(i,t,e,n)=>{let s=.5-.5*Math.cos(ae*(n||1.7)*t);i.cab[0]+=e*.24*s,i.tr[0]+=e*.03*s,i.olhar[1]+=e*.25*s},treme:(i,t,e,n,s)=>{let r=a=>Pe(s*11,a,2)*e;i.cab[2]+=r(1)*.05,i.cab[1]+=r(2)*.05,i.tr[2]+=r(3)*.02,[i.e,i.d].forEach((a,o)=>{a.p=[a.p[0]+r(5+o*3)*7,a.p[1]+r(6+o*3)*7,a.p[2]]}),i.o[0]+=r(9)*.2,i.o[1]+=r(10)*.2},ri:(i,t,e,n,s)=>{let r=Math.abs(Math.sin(ae*2.3*t));i.o[0]+=e*.5*r,i.o[1]+=e*.5*r,i.cab[0]-=e*.1*r,i.tr[0]+=e*.05*r,i.q[1]-=e*5*r,i.boca[2]+=e*.14*r},pula:(i,t,e,n)=>{let s=n||1.65,r=t*s%1,a=r<.62?Math.sin(he*r/.62):0,o=r>=.62?Math.sin(he*(r-.62)/.38):0;i.raiz[1]+=e*78*a,i.q[1]-=e*30*o,i.tr[0]+=e*.12*o,i.pe.r[0]+=e*.55*a,i.pd.r[0]+=e*.55*a,i.pe.p[2]-=e*20*a,i.pd.p[2]-=e*20*a,i.e.p[1]+=e*(34*a-40*o),i.d.p[1]+=e*(34*a-40*o),i.cab[0]+=e*(.1*o-.08*a)},danca:(i,t,e,n)=>{let s=Math.sin(ae*(n||.9)*t),r=Math.cos(ae*(n||.9)*t);i.q[0]+=e*24*s,i.q[1]-=e*9*Math.abs(r),i.qr[2]+=e*.1*s,i.qr[1]+=e*.12*r,i.tr[2]-=e*.17*s,i.cab[2]+=e*.08*s,i.o[0]+=e*.5*s,i.o[1]-=e*.5*s},acena:(i,t,e,n)=>{let s=Math.sin(ae*(n||2.2)*t),r=Math.sin(ae*(n||2.2)*t-.7);i.d.p=[i.d.p[0]+e*30*s,i.d.p[1]-e*6*Math.abs(s),i.d.p[2]],i.d.d=[i.d.d[0]+e*.48*r,i.d.d[1],i.d.d[2]],i.tr[2]+=e*.03*s},escreve:(i,t,e,n,s)=>{let r=Math.sin(s*13),a=Math.sin(s*19+1),o=s*.8%1;i.d.p=[i.d.p[0]+e*(6*r+26*(o-.5)),i.d.p[1]+e*5*a,i.d.p[2]],i.d.d=[i.d.d[0]+e*.07*r,i.d.d[1],i.d.d[2]]},aperta:(i,t,e,n)=>{let s=Math.sin(ae*(n||2.6)*t);i.d.p=[i.d.p[0],i.d.p[1]+e*16*s,i.d.p[2]],i.o[1]+=e*.25*s,i.tr[2]+=e*.015*s},apertaE:(i,t,e,n)=>{let s=Math.sin(ae*(n||2.6)*t);i.e.p=[i.e.p[0],i.e.p[1]+e*16*s,i.e.p[2]],i.o[0]+=e*.25*s,i.tr[2]-=e*.015*s},sacode:(i,t,e,n)=>{let s=Math.sin(ae*(n||3.1)*t),r=Math.cos(ae*(n||3.1)*t);i.q[2]+=e*27*s,i.q[0]+=e*12*s,i.q[1]-=e*(5+5*r),i.tr[0]-=e*.17*s,i.tr[2]-=e*.05*s,i.cab[0]+=e*.13*r,i.cab[2]+=e*.05*s,i.o[0]+=e*(.4+.4*s),i.o[1]+=e*(.4+.4*s)},soluca:(i,t,e,n,s)=>{let r=Math.pow(Math.abs(Math.sin(ae*.9*t)),3);i.o[0]+=e*.8*r,i.o[1]+=e*.8*r,i.cab[0]-=e*.05*r,i.tr[0]+=e*.03*r},respira:(i,t,e,n)=>{let s=.5-.5*Math.cos(ae*(n||.5)*t);i.ar2=(i.ar2||0)+e*s*2.6,i.o[0]+=e*.9*s,i.o[1]+=e*.9*s,i.cab[0]-=e*.1*s,i.q[1]+=e*5*s}},Mn=60,xr=4,yr=class{constructor(t,e,{sem:n=1,anda:s=null,extra:r=null,calma:a=1,semPisca:o=0,fala:c=null,sola:l=null,vento:h=0,camadas:d=[]}={}){this.camadas=d,this.vento=h,this.viradas=[];let u=null;e.forEach(([F,P,S])=>{let w=Mr(P);typeof w.giro=="number"&&(u!==null&&F>0&&Math.abs(w.giro-u)>.35&&!s&&this.viradas.push([F,(S||.5)+.12]),u=w.giro)});let m=Math.ceil((t+.2)*Mn)+1,g=[];for(let F=0;F<Fe;F++)g.push([]);let x=[];for(let F in bu)yu(x,F,bu[F]);x.forEach(([F,P])=>g[F].push([-99,.01,P])),e.forEach(([F,P,S])=>{let w=Mr(P);w.giro!==void 0&&typeof w.giro=="number"&&!w.cab&&(w.cab=[0,w.giro*.8,0]);let R=[];for(let O in w)Cn[O]&&yu(R,O,w[O]);let L=F<=0?.001:S||.5;F<=0&&(F=-98),R.forEach(([O,k])=>g[O].push([F,Cs[O][0]===15?Math.min(L,.16):(Cs[O][0]===0,L),k]))});let p=this.T=new Float32Array(m*Fe),f=new Float32Array(m*Fe),M=(F,P)=>typeof F=="function"?F(P):F;for(let F=0;F<Fe;F++){let P=g[F],S=Cs[F][3];for(let w=0;w<m;w++){let R=w/Mn-S,L=0,O=!0;for(let[k,N,z]of P){if(R<k-.14)continue;let Y=(R-k)/N;if(O){L=M(z,w/Mn),O=!1;continue}let j=Is(Y),dt=M(z,w/Mn),U=0;if(Y<0&&typeof z!="function"&&F>=4&&F<52&&!(F>=29&&F<43)){let W=Math.sin(he*qt((R-k+.14)/.14));U=-.045*(dt-L)*W*(N<.9?1:.4)}L=Ft(L,dt,j)+U}f[w*Fe+F]=L}}["e","d"].forEach((F,P)=>{let S=Cn[F][0],w=P?1:-1,R=g[S];for(let L=1;L<R.length;L++){let[O,k,N]=R[L];if(typeof N=="function"||O<-9)continue;let z=qt(Math.floor((O+.05)*Mn),0,m-1),Y=qt(Math.ceil((O+k+.05)*Mn),0,m-1);if(Y<=z+2)continue;let j=[0,1,2].map(q=>f[z*Fe+S+q]),dt=[0,1,2].map(q=>f[Y*Fe+S+q]),U=xt.c(xt.s(dt,j));if(U<30)continue;let W=Math.min(U*.2,62);for(let q=z;q<=Y;q++){let et=Math.sin(he*Is((q/Mn-O-.05)/k));f[q*Fe+S]+=w*W*.55*et,f[q*Fe+S+2]+=W*.95*et}}});for(let F=0;F<Fe;F++){let[P,S]=Cs[F];if(!P){for(let k=0;k<m;k++)p[k*Fe+F]=f[k*Fe+F];continue}let w=ae*P,R=1/(Mn*xr),L=f[F],O=0;p[F]=L;for(let k=1;k<m;k++){let N=f[(k-1)*Fe+F],z=f[k*Fe+F];for(let Y=1;Y<=xr;Y++){let j=N+(z-N)*Y/xr,dt=(z-N)*Mn,U=w*w*(j-L)+2*S*w*(dt*.55-O);O+=U*R,L+=O*R}p[k*Fe+F]=L}}["e","d"].forEach(F=>{let P=Cn[F][0];for(let S=0;S<m;S++){let w=p[S*Fe+P+19];if(w>.001)for(let R=0;R<9;R++)p[S*Fe+P+R]=Ft(p[S*Fe+P+R],f[S*Fe+P+R],w)}});let A=n*7919|0,y=()=>{A=Math.imul(A^A>>>15,1|A)+1831565813|0;let F=Math.imul(A^A>>>7,61|A);return((F^F>>>14)>>>0)/4294967296};this.pis=[];let C=.5+y()*1.6;for(;C<t;)this.pis.push(C),C+=1.7+y()*2.6,y()<.15&&(this.pis.push(C),C+=.28);let T=Cn.olhar[0];for(let F=1;F<g[T].length;F++){let P=g[T][F][0];P>.25&&y()<.7&&this.pis.push(P-.03)}this.pis=this.pis.sort((F,P)=>F-P).filter((F,P,S)=>{if(S.ok||(S.ok=-9),F-S.ok<.95)return!1;for(let[w,,R]of g[Cn.olho[0]])if(typeof R=="number"&&R>1.25&&F>w-.05&&F<w+.9)return!1;return S.ok=F,!0}),this.semPisca=o,this.sac=[];let _=0;for(;_<t+1;)this.sac.push([_,(y()-.5)*.2,(y()-.5)*.13]),_+=.45+y()*1.2;Object.assign(this,{n:m,dur:t,sem:n,anda:s,extra:r,calma:a,fala:c,sola:l});let E=this.Pn=new Float32Array(m*6),V=[[1.55,.26],[1.05,.3],[1.35,.24]],B=[0,1,2,3,4,5].map(()=>[null,0]);for(let F=0;F<m;F++){let P=this.bruto(F/Mn),S=P.raiz[0]/(this.e||1)+P.q[0]*Math.cos(P.giro)+P.q[2]*Math.sin(P.giro),w=(P.raiz[2]||0)+P.q[2]*Math.cos(P.giro)-P.q[0]*Math.sin(P.giro),R=S+(P.tr[2]+P.qr[2])*-190*Math.cos(P.giro)+(P.tr[0]+P.qr[0])*190*Math.sin(P.giro),L=w+(P.tr[0]+P.qr[0])*190*Math.cos(P.giro),O=P.giro+P.qr[1];[[S,V[0]],[w,V[0]],[R,V[1]],[L,V[1]],[O,V[2]],[P.giro+P.tr[1]+P.qr[1],V[1]]].forEach(([k,[N,z]],Y)=>{let j=B[Y];j[0]===null&&(j[0]=k);let dt=ae*N,U=1/(Mn*xr);for(let W=0;W<xr;W++)j[1]+=(dt*dt*(k-j[0])-2*z*dt*j[1])*U,j[0]+=j[1]*U;E[F*6+Y]=j[0]-k})}}canal(t){let e=qt(t*Mn,0,this.n-1.001),n=e|0,s=e-n,r=this.T;return a=>r[n*Fe+a]+(r[(n+1)*Fe+a]-r[n*Fe+a])*s}bruto(t){let e=this.canal(t),n=o=>{let[c,l]=Cn[o];if(l===1)return e(c);let h=[];for(let d=0;d<l;d++)h.push(e(c+d));return h},s={raiz:n("raiz"),giro:n("giro"),q:n("q"),qr:n("qr"),tr:n("tr"),o:n("o"),of:n("of"),cab:n("cab")},r=o=>{let c=Cn[o][0],l=(h,d)=>{let u=[];for(let m=0;m<d;m++)u.push(e(c+h+m));return u};return{p:l(0,3),d:l(3,3),n:l(6,3),c:e(c+9),f:l(10,8),livre:e(c+18),firme:e(c+19),peito:e(c+20),mundo:e(c+21),cab:e(c+22)}};s.e=r("e"),s.d=r("d");{let o=Math.cos(s.giro),c=Math.sin(s.giro),l=h=>[h[0]*o-h[2]*c,h[1],h[0]*c+h[2]*o];[s.e,s.d].forEach(h=>{if(h.mundo>.001){let d=h.mundo;h.p=xt.l(h.p,l(h.p),d),h.d=xt.l(h.d,l(h.d),d),h.n=xt.l(h.n,l(h.n),d)}})}let a=o=>{let c=Cn[o][0];return{p:[e(c),e(c+1),e(c+2)],r:[e(c+3),e(c+4),e(c+5)]}};s.pe=a("pe"),s.pd=a("pd"),s.olhar=n("olhar"),s.olho=n("olho"),s.pal=n("pal"),s.sob=n("sob"),s.boca=n("boca"),this.anda&&dg(s,this.anda(t),t);for(let[o,c]of this.viradas){let l=(t-o)/c;l>0&&l<1&&(s.pe.p[1]+=20*Math.max(0,Math.sin(ae*l)),s.pd.p[1]+=20*Math.max(0,-Math.sin(ae*l)),s.q[1]-=7*Math.sin(he*l))}for(let o of this.camadas){let[c,l,h,d=1,u=0]=o,m=Lt(l,l+.18,t)*Lt(h,h-.22,t);m>0&&fg[c](s,t-l,m*d,u,t)}return this.extra&&this.extra(s,t),s}em(t){let e=this.bruto(t),n=this.sem*13.7,s=this.calma,r=(y,C)=>Pe(t*y+n+C,n*.7+C*3.1,C),a=.5+.5*Math.sin(t*ae*.27+n);e.ar=a*1.1*s+(e.ar2||0),e.q[0]+=r(.33,1)*9*s,e.q[1]+=(a-.5)*2.4*s,e.qr[2]+=r(.33,1)*.026*s,e.tr[0]+=r(.3,2)*.016*s-a*.012*s,e.tr[1]+=r(.27,3)*.022*s,e.tr[2]+=r(.33,1.4)*-.036*s,e.o[0]+=a*.16*s,e.o[1]+=a*.16*s,e.cab[0]+=r(.42,5)*.026*s,e.cab[1]+=r(.31,6)*.05*s,e.cab[2]+=r(.36,7)*.045*s,[e.e,e.d].forEach((y,C)=>{let T=(1-y.firme)*s;y.p=[y.p[0]+r(.45,10+C*4)*5*T,y.p[1]+r(.4,11+C*4)*5*T+(a-.5)*3*T,y.p[2]+r(.38,12+C*4)*5*T],y.d=[y.d[0]+r(.5,20+C)*.05*T,y.d[1],y.d[2]+r(.5,22+C)*.05*T],y.f=y.f.map((_,E)=>E<4?_+r(.55,30+C*5+E)*.05*T:_)});let o=1;if(!this.semPisca)for(let y of this.pis){let C=t-y;C>-.01&&C<.2&&(o=Math.min(o,C<.055?1-Is((C+.01)/.06):C<.085?0:Is((C-.085)/.11)))}e.pisca=o,e.olho=e.olho.map(y=>y*o),e.sob[0]-=(1-o)*.12;let c=this.sac[0];for(let y of this.sac)y[0]<=t&&(c=y);if(e.olhar=[e.olhar[0]+c[1]*s,e.olhar[1]+c[2]*s],this.fala){let y=0;for(let[C,T]of this.fala)y=Math.max(y,Lt(C-.05,C+.08,t)*Lt(T+.08,T-.05,t));if(y>.01){let C=Math.abs(Math.sin(t*15.3+n))*.6+.4*Math.abs(Pe(t*9,n,3))*1.6,T=qt(C*.62-.05);e.boca=[Ft(e.boca[0],.92+.22*Pe(t*7,n,1),y),Ft(e.boca[1],e.boca[1]*.7+.1,y),Ft(e.boca[2],T*.62,y),Ft(e.boca[3],qt(.25+.5*Pe(t*6,n,2)),y),Ft(e.boca[4],.7,y)];let _=(E,V)=>Pe(t*E+n,V,5);e.cab[0]+=y*(.045*Math.sin(t*7.7)+.12*_(1.5,1)),e.cab[1]+=y*.16*_(1.1,2),e.cab[2]+=y*.13*_(1.2,3),e.tr[2]+=y*.07*_(.9,4),e.q[0]+=y*12*_(.8,5),e.o[0]+=y*.7*Math.max(0,_(1.3,6)),e.o[1]+=y*.7*Math.max(0,_(1.3,7)),e.sob[0]+=y*.45*_(2.2,8)}}let l=qt(t*Mn,0,this.n-1.001),h=l|0,d=l-h,u=y=>this.Pn[h*6+y]+(this.Pn[(h+1)*6+y]-this.Pn[h*6+y])*d,m=Math.cos(e.giro),g=Math.sin(e.giro),x=(y,C)=>C*Math.tanh(y/C),p=u(0),f=u(1),M=u(2),A=u(3);if(e.pano={x:x(p*m-f*g,90)*.8,z:x(p*g+f*m,90)*.8,cx:x(M*m-A*g,150),cz:x(M*g+A*m,150)-4,g:x(u(4),.9),f:t*.55+n},this.vento){let y=typeof this.vento=="function"?this.vento(t):this.vento,C=Math.abs(y),T=y*(62+15*Math.sin(t*5.3+n)+9*Math.sin(t*11.7+n*2));e.pano.x+=T*m,e.pano.z-=T*g,e.pano.cx+=1.9*T*m,e.pano.cz-=1.9*T*g,e.pano.f+=t*2.6*C,e.vento=C*1.5}return e}corpo(t){let e=this.em(t),n=s=>({p:s.p,d:s.d,n:s.n,c:s.c,f:s.f,peito:s.peito,cab:s.cab});return{R:e,pose:{raiz:[0,0,0],giro:e.giro,qp:e.q,qr:e.qr,tr:e.tr,omb:e.o,ombf:e.of,cr:[e.cab[0],qt(e.cab[1]-e.giro,-1.4,1.4),e.cab[2]],m:[n(e.e),n(e.d)],p:[e.pe,e.pd],rosto:{olhar:e.olhar,olho:e.olho,pal:e.pal,sob:e.sob,boca:e.boca,incha:e.incha||0},pano:e.pano,ar:e.ar,vento:e.vento||0}}}};function dg(i,{D:t,k:e=1,L:n=250,alt:s=1,peso:r=0,bal:a=1}){if(e<=.001)return;let o=(t/n%1+1)%1,c=g=>{g=(g%1+1)%1;let x,p=0,f=0;if(g<.6)x=n*(.3-g),f=g<.09?-.34*(1-g/.09):g>.4?.8*Is((g-.4)/.2)*.8:0;else{let M=(g-.6)/.4,A=M*M*(3-2*M);x=n*(-.3+.6*A),p=(30*Math.sin(he*Math.pow(M,.85))+4)*s*Math.sin(he*qt(M*1.02,0,1))**.4,f=Ft(.64,-.34,Is(M*1.05))}return[x,p,f]},l=c(o),h=c(o+.5),d=Math.cos(ae*o),u=Math.sin(ae*o);i.pe.p=[Ft(i.pe.p[0],-34,e),i.pe.p[1]+l[1]*e,Ft(i.pe.p[2],l[0],e)],i.pe.r=[l[2]*e,Ft(i.pe.r[1],-.08,e),0],i.pd.p=[Ft(i.pd.p[0],34,e),i.pd.p[1]+h[1]*e,Ft(i.pd.p[2],h[0],e)],i.pd.r=[h[2]*e,Ft(i.pd.r[1],.08,e),0],i.q=[i.q[0]*(1-e)+e*-9*Math.sin(ae*(o+.03))*(1+r*.6),i.q[1]-e*(8+9*Math.cos(2*ae*(o-.05)))*(1+r*.4),i.q[2]+e*3*Math.sin(2*ae*o)],i.qr=[i.qr[0]+e*.05,i.qr[1]-e*.17*d,i.qr[2]+e*.055*u],i.tr=[i.tr[0]+e*(.035+.02*Math.cos(2*ae*o+.6)),i.tr[1]+e*.3*Math.cos(ae*(o-.03)),i.tr[2]-e*.075*Math.sin(ae*(o-.03))],i.cab[0]+=e*.022*Math.cos(2*ae*(o-.09)),i.cab[2]+=e*.022*u;let m=(g,x,p)=>{let f=g.livre*e*a,M=p*100,A=302+Math.max(0,p)*62+Math.max(0,-p)*22;g.p=xt.l(g.p,[x*(126-Math.max(0,p)*20),A,18+M],f),g.d=xt.l(g.d,[x*.02-x*Math.max(0,p)*.15,-1+Math.max(0,p)*.62,.12+p*.6],f),g.peito=Ft(g.peito,.25,f)};m(i.e,-1,-Math.cos(ae*(o-.045))),m(i.d,1,Math.cos(ae*(o-.045)))}var br=5200,Tr=Math.PI,ol=i=>Math.pow(Math.max(i,0),2.2),en=null,Do=null,wr,ui,dn,Ar,fi,$i,Sr=1100,Ps=1960,ll={},Su={};function pg(){if(en)return;let i=document.createElement("canvas");en=new To({canvas:i,alpha:!0,antialias:!0,preserveDrawingBuffer:!0,premultipliedAlpha:!0}),en.setPixelRatio(1),en.setSize(Sr,Ps,!1),en.toneMapping=er,en.toneMappingExposure=1.02,en.shadowMap.enabled=!0,en.shadowMap.type=Gi,en.setScissorTest(!0),en.setClearColor(0,0),Do=vu(),wr=new Vs,ui=new sn(10,1,2500,9e3),ui.matrixAutoUpdate=!0,dn=new zi("#fff",2.5),dn.castShadow=!0,dn.shadow.mapSize.set(1024,1024),dn.shadow.bias=-8e-4,dn.shadow.normalBias=2.2,dn.shadow.radius=3,Ar=new Qs("#fff","#888",1),fi=new zi("#fff",1),$i=new zi("#fff",1),wr.add(dn,dn.target,Ar,fi,fi.target,$i,$i.target)}var mg=i=>ll[i]||(ll[i]=new Io(Dt[i.split("#")[0]],Do));function gg(i,t,e,n){return Su[i]||(Su[i]=new yr(t,typeof e=="function"?e():e,typeof n=="function"?n():n||{}))}function _g(i,t,e,n,{e:s=1,giro:r=1.12,L:a=250,peso:o=0,bal:c=1,alt:l=1}={}){let h=Math.sign(t-i)||1,d=.35,u=.45,m=n-e,g=1/(m-d/2-u/2),x=M=>{let A=qt(M-e,0,m),y;if(A<d)y=g*A*A/(2*d);else if(A<m-u)y=g*(d/2+A-d);else{let C=m-A;y=1-g*C*C/(2*u)}return y},p=h*r,f=Math.abs(t-i)/s;return{giro:p,raiz:M=>[(i+(t-i)*x(M)-i)/s,0,0],anda:M=>({D:f*x(M)/Math.sin(r),k:Lt(e-.02,e+d,M)*Lt(n+.05,n-u*.8,M),L:a,peso:o,bal:c,alt:l})}}function xg({x:i,y:t,e=1,giro:n=1,raiz:s,pe:r,pd:a}){let o=(c,l)=>{let[,h,d]=c[0],u=0;for(let m=1;m<c.length;m++){let[g,x,p,f=.4,M=0]=c[m],A=qt((l-g+f)/f);if(A<=0)break;let y=A*A*(3-2*A),C=M?Lt(0,.62,A):y;h=Ft(h,x,y),d=Ft(d,p,C)-M*Math.sin(Tr*A),u=A<1&&M?A:0}return[h,d,u]};return{raiz:c=>{let[l,h]=o(s,c);return[(l-i)/e,(t-h)/e,0]},extra:(c,l)=>{let[h,d]=o(s,l);[[c.pe,r,-1],[c.pd,a,1]].forEach(([u,m,g])=>{let[x,p,f]=o(m,l);u.p=[g*38,(d-p)/e,(x-h)/e/Math.sin(n)],u.r=[f?.75*Math.sin(Tr*Math.min(1,f*1.5))*(f<.66?1:0):0,g*.1,0]})}}}var cl=new J;function vg(i,t,e,{al:n=1,res:s=1,sombraNoFundo:r=0,incl:a=.045,so:o=null}={}){pg();let c=Array.isArray(t)?t:[t],l=c[0],h=i.getTransform(),d=Math.hypot(h.a,h.b),[u,m,g]=[l.x,l.y,l.e||1],x=1e9,p=1e9,f=-1e9,M=-1e9,A=[],y=[],C=Math.cos(a),T=Math.sin(a),_=D=>{let Wt=(D.y-430)*C-D.z*T,Jt=(D.y-430)*T+D.z*C,pt=br/(br-Jt);return[u+D.x*pt*g,m-(430+Wt*pt)*g]};c.forEach(D=>{let Wt=D.e||1,Jt=D.f.corpo(D.t),pt=mg(D.n),st=Jt.R.raiz,kt=D.x+st[0]*Wt,Rt=D.y-st[1]*Wt,Ot=Wt/g*(Dt[D.n.split("#")[0]].esc||1),I=[null,null],v=()=>{pt.pose(Jt.pose),pt.G.scale.setScalar(Ot),pt.G.position.set((kt-u)/g,-(Rt-m)/g,(D.z||0)+(st[2]||0)),pt.G.rotation.set(0,Jt.pose.giro,D.rot||0,"ZYX")};v(),pt.bra.forEach((mt,K)=>{let it=D.mao&&D.mao[K?"d":"e"];if(Object.values(mt.pr||{}).forEach(rt=>{rt.visible=!1}),!it)return;let[Mt,bt]=Array.isArray(it)?it:[it,{}],G=Mt+JSON.stringify(bt||{});if(mt.pr=mt.pr||{},!mt.pr[G]){let rt=al[Mt](Do,bt||{});rt.traverse(_t=>{_t.isMesh&&(_t.castShadow=_t.receiveShadow=!0)}),bt&&bt.vira&&(rt.scale.x=-1),bt&&bt.gira&&rt.rotation.set(...bt.gira),bt&&bt.poe&&rt.position.set(...bt.poe),bt&&bt.esc&&rt.scale.multiplyScalar(bt.esc),K===1&&(rt.position.x*=-1,rt.rotation.y*=-1,rt.rotation.z*=-1,rt.scale.x*=-1),mt.mao.G.add(rt),mt.pr[G]=rt}let Q=mt.pr[G];Q.visible=!0,I[K]=Q,Q.userData.eixo&&bt&&bt.ang&&Q.userData.eixo.rotation.set(...bt.ang)});let X=mt=>{pt.G.updateMatrixWorld(!0);let K=I[mt];return K&&K.userData.ponta?K.localToWorld(cl.set(...K.userData.ponta)):pt.bra[mt].mao.G.localToWorld(cl.set(0,44,16))};if(D.mira)for(let mt=0;mt<3;mt++){let K=0;["e","d"].forEach((it,Mt)=>{let bt=D.mira[it];if(!bt)return;let[G,Q,rt=1]=bt;if(rt<=0)return;let[_t,wt]=_(X(Mt)),At=(G-_t)/g/Ot,Yt=-(Q-wt)/g/Ot,lt=Jt.pose.giro,jt=Jt.pose.m[Mt];Jt.pose.m[Mt]={...jt,p:[jt.p[0]+At*Math.cos(lt)*rt,jt.p[1]+Yt*rt,jt.p[2]+At*Math.sin(lt)*rt]},K=1}),K&&v()}if(pt.cab.ch&&(pt.cab.ch.position.y=D.chY||0,pt.cab.ch.rotation.z=D.chR||0),pt.voa&&(pt.voa.visible=!1),D.chap){let{m:mt="d",w:K=0,k:it="panama",ang:Mt=[1.1,0,0],of:bt=[0,0,0],esc:G=.8}=D.chap,Q=pt.voa;if(!Q){Q=pt.voa=new re;let Bt=al[it](Do).userData.eixo.children[0];Bt.position.set(0,0,0),Bt.castShadow=Bt.receiveShadow=!0,Q.add(Bt),pt.G.add(Q)}Q.visible=!0,pt.G.updateMatrixWorld(!0);let rt=pt.G.matrixWorld.clone().invert().multiply(pt.cab.G.matrixWorld),_t=new J,wt=new Be,At=new J;rt.decompose(_t,wt,At),wt.multiply(new Be().setFromEuler(new cn(-.07,0,0)));let Yt=new Be().setFromEuler(new cn(...Mt,"YXZ")),lt=pt.bra[mt==="d"?1:0].palma,jt=new J(0,-92*G,0).applyQuaternion(Yt).add(new J(lt[0]+bt[0],lt[1]+bt[1],lt[2]+bt[2]));Q.position.lerpVectors(_t,jt,K),Q.quaternion.slerpQuaternions(wt,Yt,K),Q.scale.setScalar(Ft(At.x,G,K))}if(D.so){pt.G.children.forEach(K=>{K.userData.v=K.visible,K.visible=!1});let mt=K=>D.so==="maos"||D.so==="bracos"||D.so.endsWith(K?"d":"e");pt.bra.forEach((K,it)=>{mt(it)&&(K.mao.G.visible=!0,D.so.startsWith("braco")&&(K.pele.malha.visible=!0,K.manga&&(K.manga.malha.visible=!0),K.punho&&(K.punho.malha.visible=!0)))}),pt.escondido=1}wr.add(pt.G),A.push(pt);let ut=(D.larg||360)*Wt,at=(D.altura||1090)*Wt;x=Math.min(x,kt-ut),f=Math.max(f,kt+ut),p=Math.min(p,Rt-at),M=Math.max(M,Rt+(D.abaixo||70)*Wt),D.caixa&&([x,p,f,M]=D.caixa),pt.G.updateMatrixWorld(!0);let yt=mt=>_(pt.G.localToWorld(cl.set(...mt)));y.push({X:kt,Y:Rt,R:Jt.R,mao:{e:yt(pt.bra[0].palma),d:yt(pt.bra[1].palma)},ponta:{e:I[0]?_(X(0)):null,d:I[1]?_(X(1)):null},cab:yt(pt.centroCab),loc:yt,corpo:pt})});let E=(D,Wt)=>[h.a*D+h.c*Wt+h.e,h.b*D+h.d*Wt+h.f],[V,B]=E(x,p),[F,P]=E(f,M),S=i.canvas.width,w=i.canvas.height,R=Math.max(0,Math.floor(Math.min(V,F))),L=Math.max(0,Math.floor(Math.min(B,P))),O=Math.min(S,Math.ceil(Math.max(V,F))),k=Math.min(w,Math.ceil(Math.max(B,P))),N=O-R,z=k-L,Y=()=>A.forEach(D=>{wr.remove(D.G),D.escondido&&(D.G.children.forEach(Wt=>{Wt.visible=Wt.userData.v}),D.escondido=0)});if(N<4||z<4)return Y(),y;(N>Sr||z>Ps)&&(Sr=Math.max(Sr,N),Ps=Math.max(Ps,z),en.setSize(Sr,Ps,!1));let[j,dt]=E(u,m),U=g*d,W=430,q=2500,et=q/br,nt=(R-j)/U*et,ot=(O-j)/U*et,ct=((dt-L)/U-W)*et,ht=((dt-k)/U-W)*et;ui.position.set(0,W+Math.sin(a)*br,Math.cos(a)*br),ui.rotation.set(-a,0,0),ui.updateMatrixWorld(),ui.projectionMatrix.makePerspective(nt,ot,ct,ht,q,9e3),ui.projectionMatrixInverse.copy(ui.projectionMatrix).invert();let gt=e.amb,vt=e.sol[1],St=e.sol[0],Xt=gt.map(ol),Tt=gt.map((D,Wt)=>ol(D+vt[Wt]*.96)),Ut=c.map(D=>(D.x-u)/g),Ht=c.map(D=>-(D.y-m)/g),ue=(Math.min(...Ut)+Math.max(...Ut))/2,Kt=Math.min(...Ht),be=430+Kt/2;Ar.color.setRGB(...Xt.map(D=>D*1.12),Fn),Ar.groundColor.setRGB(Xt[0]*.62,Xt[1]*.52,Xt[2]*.46,Fn),Ar.intensity=Tr,dn.color.setRGB(...Tt.map((D,Wt)=>Math.max(0,D-Xt[Wt])),Fn),dn.intensity=Tr*1.12;let Se=Math.hypot(...St);dn.position.set(ue+St[0]/Se*1500,470-St[1]/Se*1500,Math.max(St[2]/Se,.35)*1500),dn.target.position.set(ue,430,0);let Me=430+(Math.max(...Ut)-Math.min(...Ut))/2+(c.length>1?80:0);Object.assign(dn.shadow.camera,{left:-Me,right:Me,top:640,bottom:-640+Kt,near:200,far:3e3}),dn.shadow.camera.updateProjectionMatrix();{let D=Tt[0]*.3+Tt[1]*.5+Tt[2]*.2;$i.color.setRGB(...[1.16,.98,.8].map((Wt,Jt)=>Ft(Tt[Jt],D*Wt,.75)),Fn)}if($i.intensity=Tr*(e.frente??.23),$i.position.set(ue+60,520,1600),$i.target.position.set(ue,520,0),e.contra){let[D,Wt,Jt]=e.contra,pt=Math.hypot(...D)||1;fi.visible=!0,fi.color.setRGB(...Wt.map(ol),Fn),fi.intensity=1.45*Jt,fi.position.set(ue+D[0]/pt*900,430-D[1]/pt*900,-620),fi.target.position.set(ue,430,0)}else fi.visible=!1;return en.setViewport(0,0,N,z),en.setScissor(0,0,N,z),en.clear(),en.render(wr,ui),Y(),i.save(),i.setTransform(1,0,0,1,0,0),i.globalAlpha*=n,r&&(i.shadowColor=`rgba(10,4,4,${.4*r})`,i.shadowBlur=34*d,i.shadowOffsetX=16*d,i.shadowOffsetY=20*d),i.drawImage(en.domElement,0,Ps-z,N,z,R,L,N,z),i.restore(),y}window.ELENCO3D=hl;})();
