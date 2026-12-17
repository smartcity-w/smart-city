const { expect } = require("chai");
const { ethers } = require("hardhat");

describe("Smart City starter contracts", function () {
  it("deploys CitizenToken", async function () {
    const [owner] = await ethers.getSigners();
    const Token = await ethers.getContractFactory("CitizenToken");
    const token = await Token.deploy(owner.address);
    await token.waitForDeployment();
    expect(await token.name()).to.equal("Urban Citizen Token");
  });

  it("creates an urban alert", async function () {
    const [owner] = await ethers.getSigners();
    const Alerts = await ethers.getContractFactory("UrbanAlerts");
    const alerts = await Alerts.deploy(owner.address);
    await alerts.waitForDeployment();
    await alerts.createAlert("environment", "Pollution threshold exceeded");
    expect(await alerts.nextAlertId()).to.equal(2);
  });
});
