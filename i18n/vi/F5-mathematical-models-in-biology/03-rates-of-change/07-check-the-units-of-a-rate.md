---
title: Kiểm tra đơn vị của một tốc độ
source: content/F5-mathematical-models-in-biology/03-rates-of-change/07-check-the-units-of-a-rate.md
source_hash: "544c42b6"
translator: agent:f5-ch03
reviewed_by: ""
---

Một sinh viên ghi vào vở rằng caffeine rời khỏi máu theo quy luật $dc/dt = -g$, với $g = 0.12$. Người bạn bên cạnh nhìn năm giây rồi nói: "Không thể đúng được." Người bạn này chẳng biết gì về caffeine. Họ đã thấy điều gì?

Họ đã thấy các đơn vị. Ở vế trái là một nồng độ chia cho thời gian, miligam trên lít trong mỗi giờ. Ở vế phải là một con số mỗi giờ. Hai thứ ấy không bao giờ bằng nhau được, cũng như ba kilômét không bao giờ bằng hai ngày. Thiếu một chữ, chữ $c$.

## Số hạng nào cũng có cùng đơn vị

Trong một phương trình tốc độ, mỗi số hạng là một dòng đi vào hay đi ra khỏi cùng một ô. Vậy mỗi số hạng phải có đơn vị của ô chia cho thời gian. Hãy thử với phương trình của lũ cò:

| Số hạng | Nó gồm những gì | Đơn vị của nó |
|---|---|---|
| $dx/dt$ | số con chia cho số giờ | con mỗi giờ |
| $k$ | số con bay tới trong mỗi giờ | con mỗi giờ |
| $g\,x$ | mỗi giờ, nhân với số con | con mỗi giờ |

Cả ba khớp nhau. (Trong hệ đơn vị quốc tế, một số đếm không có đơn vị riêng [@bipm2019]. Dù vậy, khi kiểm tra bạn hãy coi "con" là một đơn vị. Làm thế sẽ bắt được nhiều lỗi hơn.)

::: definition def:f5-03-dimensional-check (Kiểm tra thứ nguyên) {lean="none: a rule about units, which the types of numbers in the proofs do not carry"}
Phép **kiểm tra thứ nguyên** của một phương trình hỏi ba điều. Mọi số hạng được cộng với nhau hay đặt bằng nhau có cùng đơn vị không? Mọi thứ đứng trong số mũ hay trong logarit có phải là một số thuần tuý không? Và mỗi tham số có đúng đơn vị mà câu nói bằng lời của nó cho không? Một phương trình trượt một trong ba điều này là sai. Một phương trình qua được cả ba vẫn có thể sai.
:::

Câu hỏi thứ hai tìm ra một lỗi thường gặp. Trong $e^{-g t}$, số mũ là một tốc độ mỗi giờ nhân với số giờ, tức một số thuần tuý. Nếu bạn viết $e^{-g}$, số mũ mang đơn vị "mỗi giờ", và đáp số sẽ đổi khi có người đo thời gian bằng phút. Cũng vì lẽ đó mà ta đã lấy logarit của $c/c_0$ chứ không phải của $c$. Đơn vị cũng phải đi cùng con số: 0,12 mỗi giờ là 0,002 mỗi phút.

## Điều đơn vị cho biết trước khi bạn tính

Khi ruộng trống lúc đầu, lũ cò cần bao lâu để tới gần mức của chúng? Đáp số chỉ có thể phụ thuộc vào hai tham số: $k$ tính bằng con mỗi giờ và $g$ tính bằng "mỗi giờ". Hãy thử dựng một thời gian từ hai thứ ấy. Đơn vị "con" chỉ có trong $k$, và không có gì để triệt tiêu nó. Vậy $k$ không thể có mặt trong đáp số, và cái còn lại là $1/g$. Mọi khoảng thời gian thuộc về quá trình này đều là một số thuần tuý nhân với $1/g$: thời gian để đi nửa đường là 0,693 nhân $1/g$, và thời gian để tới 95 phần trăm mức cân bằng là 3,0 nhân $1/g$.

Nhưng hãy để ý điều kiện. Nếu bạn hỏi khi nào con cò thứ một trăm bay tới, thì con số 100 đem đơn vị "con" vào câu hỏi, và đáp số có phụ thuộc vào $k$. Lập luận này chỉ tốt bằng bản kê của bạn về mọi thứ có ảnh hưởng.

## Điều phép kiểm tra không tìm ra

::: pitfall pit:f5-03-units-are-not-enough (Đơn vị đúng, phương trình sai)
Phép kiểm tra không thấy được một số thuần tuý, một dấu hay một câu chuyện sai. $dx/dt = k + g\,x$ qua được, dù dấu bị sai. $t_{1/2} = 1/g$ qua được, dù thiếu thừa số $\ln 2$. Và $dc/dt = -m$ qua được với caffeine khi $m$ tính bằng miligam trên lít mỗi giờ, dù caffeine mất đi theo những phần bằng nhau. Hai lỗi đầu bạn tìm ra bằng một con số. Lỗi thứ ba bạn chỉ tìm ra bằng số liệu.
:::

::: check chk:f5-03-find-the-fault
Xét theo đơn vị, cái nào trong các phương trình này có thể đúng? Chữ $x$ đếm số cò, $k$ là con mỗi giờ, $g$ là mỗi giờ và $t$ là thời gian. (a) $dx/dt = k - g$. (b) $x = (k/g)\,e^{-g t}$. (c) $x = k\,e^{-t}$.
:::
