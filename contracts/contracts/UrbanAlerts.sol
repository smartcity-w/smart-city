// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "@openzeppelin/contracts/access/Ownable.sol";

contract UrbanAlerts is Ownable {
    uint256 public nextAlertId = 1;

    struct Alert {
        string domain;
        string description;
        address reporter;
        uint256 createdAt;
        bool active;
    }

    mapping(uint256 => Alert) public alerts;
    event AlertCreated(uint256 indexed alertId, string domain, address indexed reporter);

    constructor(address initialOwner) Ownable(initialOwner) {}

    function createAlert(string calldata domain, string calldata description)
        external
        returns (uint256 alertId)
    {
        alertId = nextAlertId++;
        alerts[alertId] = Alert(domain, description, msg.sender, block.timestamp, true);
        emit AlertCreated(alertId, domain, msg.sender);
    }

    function closeAlert(uint256 alertId) external onlyOwner {
        require(alerts[alertId].createdAt != 0, "Unknown alert");
        alerts[alertId].active = false;
    }
}
