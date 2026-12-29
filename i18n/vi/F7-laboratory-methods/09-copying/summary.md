---
title: Tóm tắt
source: content/F7-laboratory-methods/09-copying/summary.md
source_hash: "96f51e04"
translator: agent:f7-ch09
reviewed_by: ""
---

@fig:f7-09-summary đặt cả chương lên một trang.

::: figure fig:f7-09-summary {fig=f7-09-summary width=1 alt="Bốn phần. Nhân lên: một cây gồm các đường phân đôi từ một đến tám. Đếm ngược: hai đường cong dâng lên với một ngưỡng đứt nét, và một mũi tên hai đầu giữa chúng. Nghi ngờ: một bản gel có một vạch trong làn nước. Đếm chỗ tối: một bãi gồm các chấm sáng và tối."}
:::

Một đoạn DNA trong một hệ gene thì quá ít để nhìn thấy và nấp quá kĩ để nhặt ra. Vì vậy nó được sao chép ngay tại chỗ. DNA polymerase chỉ có thể kéo dài một mạch đã có sẵn, và hai mồi ngắn quyết định nó bắt đầu ở đâu (@sec:a-needle-that-makes-its-own-haystack).

Trong [PCR]{.idx}, mỗi chu kì dùng nhiệt tách hai mạch, để các mồi bắt cặp, rồi lấp đầy (@def:f7-09-pcr; @mech:f7-09-first-cycles). Sau $n$ vòng, $2^n - 2n$ trong $2^n$ mảnh có độ dài đúng ở cả hai mạch: không mảnh nào sau vòng 2, hai mảnh sau vòng 3 (@ex:f7-09-right-pieces; @sec:three-temperatures-one-cycle).

Nếu trong mỗi vòng mỗi phân tử được chép với xác suất $p$, thì $N$ phân tử trung bình trở thành $N(1+p)^n$ (@prop:f7-09-expected-copies). Ba mươi vòng với $p = 0.9$ cho chưa đến một phần tư số bản sao của $p = 1$ (@ex:f7-09-thirty-rounds). Khi lúc đầu có ít phân tử, may rủi của các vòng đầu quyết định nhiều. Đến cuối là một đoạn bình nguyên (@sec:thirty-doublings).

[PCR định lượng]{.idx} theo dõi ánh sáng trong mỗi chu kì (@def:f7-09-qpcr). [Chu kì định lượng]{.idx} nhỏ khi lúc đầu có nhiều DNA (@def:f7-09-quantification-cycle). Với $p = 1$, một thừa số mười là 3,32 chu kì, và độ dốc của một dãy pha loãng cho biết $p$ (@ex:f7-09-tenfold-steps). Thông điệp của protein X tăng lên khoảng mười lần, còn protein tăng ba lần (@ex:f7-09-message-of-x; @sec:the-cycle-at-which-it-shows).

Một phân tử đi lạc trở thành cả một đám đông. Làn nước kiểm tra bước cuối cùng, mẫu trắng chiết kiểm tra trọn con đường, còn thứ bẩn nằm trên chính mẫu thì cần những câu hỏi khác (@ev:f7-09-old-bone; @sec:one-molecule-from-last-week).

[PCR kĩ thuật số]{.idx} đếm bằng có và không (@def:f7-09-digital-pcr). Tỉ lệ các giếng tối là $e^{-m}$, nên $m$ là số đối của lôgarit của tỉ lệ ấy (@prop:f7-09-empty-wells; @ex:f7-09-count-the-dark; @sec:twenty-thousand-tiny-tubes).

Cũng cách sao chép ấy gọi tên một cây trong túi trà và một con ếch trong ao (@ev:f7-09-frog-in-the-pond; @sec:copying-across-scales). Hầu hết các nhầm lẫn với nó là nhầm lẫn khi đếm (@sec:copying-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| PCR (phản ứng chuỗi polymerase) | @sec:three-temperatures-one-cycle |
| PCR định lượng | @sec:the-cycle-at-which-it-shows |
| chu kì định lượng | @sec:the-cycle-at-which-it-shows |
| PCR kĩ thuật số | @sec:twenty-thousand-tiny-tubes |

## Nhớ lại

::: check chk:f7-09-recall
1. Vì sao DNA polymerase cần một mồi?
2. Ba việc nào xảy ra trong một chu kì, và ở loại nhiệt độ nào?
3. Từ một mảnh lúc đầu, sau vòng 4 có bao nhiêu mảnh có độ dài đúng ở cả hai mạch?
4. Sau $n$ vòng với xác suất $p$, trung bình $N$ phân tử trở thành bao nhiêu?
5. Với $p = 1$, hai ống khác nhau mười lần thì cách nhau bao nhiêu chu kì?
6. Một độ dốc cho $p = 1.10$ nói với bạn điều gì?
7. Mẫu trắng chiết thấy được gì mà làn nước không thấy?
8. Những liên kết yếu nào giữ hai mạch của DNA với nhau? (Tập F2, Chương 5, Các lực yếu.)
9. Khi nào việc đọc lại cùng một mẻ cấy không phải là một thí nghiệm mới? (Tập F4, Chương 4, Đơn vị.)
10. Hệ gene của nấm men làm bánh có khoảng bao nhiêu cặp base? (Tập F1, Chương 13, Hệ gene.)
:::
